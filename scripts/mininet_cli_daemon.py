#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) — Real Mininet PTY CLI Bridge Daemon (Runs on VM 2 / ptcl_vm2_mininet)
Spawns the real `topology/ptcl_flashfiber_topo.py` inside a Linux PTY (pseudo-terminal),
captures live `mininet>` stdout/stderr in real time, and exposes an internal HTTP API (:5001)
so the NOC Web Portal (https://dcnp.basilsaeedbari.com) can:
  - Stream real-time Mininet CLI output (GET /logs)
  - Send real interactive commands into `mininet>` (POST /exec)
  - Restart Mininet cleanly if needed (POST /restart)
"""

from collections import deque
import json
import os
import pty
import select
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("MN_API_PORT", "5001"))
CONTROLLER_IP = os.environ.get("CONTROLLER_IP", "sdn-controller")
SFLOW_IP = os.environ.get("SFLOW_IP", "sflow-rt")


class MininetPTYManager:
    def __init__(self):
        self.lock = threading.Lock()
        self.buffer = deque(maxlen=600)
        self.master_fd = None
        self.proc = None
        self.running = False
        self.start_mininet()

    def _append(self, text: str):
        with self.lock:
            for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
                if line or (self.buffer and self.buffer[-1] != ""):
                    self.buffer.append(line)

    def start_mininet(self):
        with self.lock:
            if self.proc and self.proc.poll() is None:
                try:
                    self.proc.terminate()
                except Exception:
                    pass
            self.buffer.clear()

        self._append(f"[VM2-MININET] Starting real Mininet PTCL FlashFiber topology (controller={CONTROLLER_IP}, sflow={SFLOW_IP})...")
        # Clean any stale Mininet state first
        subprocess.run(["mn", "-c"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        master_fd, slave_fd = pty.openpty()
        cmd = [
            "python3", "-u", "topology/ptcl_flashfiber_topo.py",
            "--controller-ip", CONTROLLER_IP,
            "--sflow-ip", SFLOW_IP,
        ]
        try:
            proc = subprocess.Popen(
                cmd,
                stdin=slave_fd,
                stdout=slave_fd,
                stderr=slave_fd,
                close_fds=True,
                env={**os.environ, "PYTHONUNBUFFERED": "1", "TERM": "dumb"},
            )
            os.close(slave_fd)
            self.master_fd = master_fd
            self.proc = proc
            self.running = True
            t = threading.Thread(target=self._reader_loop, args=(master_fd, proc), daemon=True)
            t.start()
        except Exception as e:
            os.close(master_fd)
            os.close(slave_fd)
            self._append(f"[VM2-MININET-ERROR] Failed to launch Mininet PTY: {e}")

    def _reader_loop(self, fd: int, proc: subprocess.Popen):
        while True:
            try:
                r, _, _ = select.select([fd], [], [], 0.5)
                if r:
                    data = os.read(fd, 4096)
                    if not data:
                        break
                    self._append(data.decode("utf-8", errors="replace"))
                elif proc.poll() is not None:
                    self._append(f"[VM2-MININET] Process exited with code {proc.returncode}.")
                    break
            except OSError:
                break
        self.running = False

    def send_command(self, cmd: str) -> dict:
        cmd = cmd.strip()
        if not cmd:
            return {"status": "empty"}
        if self.proc and self.proc.poll() is None and self.master_fd is not None:
            try:
                os.write(self.master_fd, (cmd + "\n").encode("utf-8"))
                return {"status": "sent_to_mininet_pty", "cmd": cmd}
            except Exception as e:
                return {"status": "error", "error": str(e)}
        # If Mininet exited (e.g., host kernel lacks OVS module), execute real shell diagnostic inside VM 2 container
        self._append(f"vm2-shell$ {cmd}")
        try:
            out = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, timeout=15).decode("utf-8", errors="replace")
            self._append(out)
            return {"status": "executed_in_vm2_shell", "cmd": cmd}
        except Exception as e:
            self._append(f"[SHELL-ERR] {e}")
            return {"status": "error", "error": str(e)}

    def get_logs(self) -> dict:
        with self.lock:
            lines = list(self.buffer)
        alive = bool(self.proc and self.proc.poll() is None)
        return {
            "mininet_alive": alive,
            "pid": self.proc.pid if self.proc else None,
            "lines": lines,
            "text": "\n".join(lines),
        }


manager = MininetPTYManager()


class Handler(BaseHTTPRequestHandler):
    def _json(self, obj: dict, code: int = 200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/logs" or self.path == "/status":
            self._json(manager.get_logs())
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            data = {}
        if self.path == "/exec":
            res = manager.send_command(str(data.get("cmd", "")))
            self._json(res)
        elif self.path == "/restart":
            manager.start_mininet()
            self._json({"status": "restarted"})
        else:
            self._json({"error": "not found"}, 404)

    def log_message(self, *args):
        return


if __name__ == "__main__":
    print(f"[MN-CLI-DAEMON] Mininet PTY HTTP Bridge listening on 0.0.0.0:{PORT}")
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
