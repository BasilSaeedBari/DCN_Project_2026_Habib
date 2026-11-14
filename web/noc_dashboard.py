#!/usr/bin/env python3
"""
PTCL 2010 SDN - Interactive NOC Web Controller & Attack Simulator
Runs on VM 2 (Mininet Host) in isolation on Port 5000.
Built with Python 3 standard library (zero external dependencies required).

Provides a clean browser dashboard for presentation day:
- Trigger Baseline Game Session (CS 1.6 / TF2)
- Trigger Direct Rage DoS (UDP 27015 Flood)
- Trigger Targeted Subscriber ADSL Choking
- Trigger Indirect DDoS (Crossfire Attack on Backbone Transit)
- Trigger SDN Defense Actions via REST
- Live command execution output streaming
"""

import os
import sys
import json
import time
import subprocess
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

PORT = 5000
running_processes = {}

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PTCL PIE 2010 — SDN Network Operations Center</title>
    <style>
        :root {
            --bg: #0B132B;
            --card-bg: #1C2541;
            --border: #3A506B;
            --cyan: #00EBC7;
            --green: #10B981;
            --red: #EF4444;
            --amber: #F59E0B;
            --text: #F8FAFC;
            --text-dim: #94A3B8;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
        body { background: var(--bg); color: var(--text); padding: 24px; }
        .header { display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid var(--border); padding-bottom: 16px; margin-bottom: 24px; }
        .header h1 { font-size: 24px; color: var(--cyan); }
        .header .badge { background: var(--border); padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600; color: var(--green); }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 20px; }
        .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.3); }
        .card h2 { font-size: 17px; margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
        .card.red { border-top: 4px solid var(--red); }
        .card.green { border-top: 4px solid var(--green); }
        .card.amber { border-top: 4px solid var(--amber); }
        .card.cyan { border-top: 4px solid var(--cyan); }
        p { font-size: 13px; color: var(--text-dim); margin-bottom: 16px; line-height: 1.4; }
        .form-group { margin-bottom: 12px; }
        label { display: block; font-size: 12px; color: var(--text-dim); margin-bottom: 4px; text-transform: uppercase; font-weight: 600; }
        input, select { width: 100%; background: #0F172A; border: 1px solid var(--border); color: var(--text); padding: 8px 12px; border-radius: 6px; font-size: 13px; }
        .btn { width: 100%; padding: 10px; border-radius: 6px; border: none; font-size: 13px; font-weight: 600; cursor: pointer; transition: all 0.2s; margin-top: 8px; }
        .btn-green { background: var(--green); color: #000; }
        .btn-red { background: var(--red); color: #fff; }
        .btn-amber { background: var(--amber); color: #000; }
        .btn-cyan { background: var(--cyan); color: #000; }
        .btn-kill { background: #334155; color: #fff; margin-top: 6px; }
        .btn:hover { opacity: 0.9; transform: translateY(-1px); }
        .console-container { grid-column: 1 / -1; background: #030712; border: 1px solid var(--border); border-radius: 12px; padding: 16px; margin-top: 10px; }
        .console-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; border-bottom: 1px solid #1E293B; padding-bottom: 8px; }
        .console-header h3 { font-size: 14px; color: var(--cyan); }
        pre { background: transparent; color: #10B981; font-family: 'Consolas', monospace; font-size: 12px; height: 180px; overflow-y: auto; white-space: pre-wrap; word-break: break-all; }
    </style>
</head>
<body>
    <div class="header">
        <div>
            <h1>PTCL 2010 PIE — SDN Network Operations Center</h1>
            <p style="margin:0;">Task 2 Interactive Scenario Controller (Habib University | DCN Fall 2026)</p>
        </div>
        <div class="badge">VM 2 CONNECTED — PORT 5000</div>
    </div>

    <div class="grid">
        <!-- Baseline Card -->
        <div class="card green">
            <h2>🎮 Act 1: CS 1.6 Gameplay</h2>
            <p>Runs legitimate 64-tick UDP traffic between h_gamer1 and h_game (10.3.0.10:27015). Target baseline: 25ms RTT.</p>
            <div class="form-group">
                <label>Tickrate (Packets/Sec)</label>
                <input type="number" id="base_tick" value="64">
            </div>
            <button class="btn btn-green" onclick="runAction('start_game')">▶ Start Gaming Session</button>
            <button class="btn btn-kill" onclick="runAction('stop_all')">⏹ Stop Session</button>
        </div>

        <!-- Direct Rage DoS Card -->
        <div class="card red">
            <h2>🔥 Act 2: Direct Rage DoS</h2>
            <p>h_rage floods game server with UDP 27015 packets. Watch gamer ping jump to 380ms+.</p>
            <div class="form-group">
                <label>Target IP & Port</label>
                <input type="text" id="rage_target" value="10.3.0.10:27015">
            </div>
            <button class="btn btn-red" onclick="runAction('rage_dos')">⚡ Launch Rage Flood</button>
            <button class="btn btn-cyan" onclick="runAction('rage_defense')">🛡️ Trigger SDN Micro-Quarantine</button>
        </div>

        <!-- Targeted Subscriber Card -->
        <div class="card amber">
            <h2>🎯 Act 3: Targeted ADSL Choke</h2>
            <p>Attacks victim's 2 Mbps residential line directly to induce bufferbloat and crash modem queue.</p>
            <div class="form-group">
                <label>Victim IP</label>
                <input type="text" id="victim_ip" value="10.2.0.10">
            </div>
            <button class="btn btn-amber" onclick="runAction('victim_flood')">⚡ Flood Victim ADSL</button>
            <button class="btn btn-cyan" onclick="runAction('victim_shield')">🛡️ Trigger Ingress Shield</button>
        </div>

        <!-- Indirect Crossfire Card -->
        <div class="card cyan">
            <h2>🌐 Act 4: Indirect DDoS (Crossfire)</h2>
            <p>Bots flood decoy servers behind s1 ↔ s5. Game server sees NO attack, but backbone transit link is 100% choked!</p>
            <div class="form-group">
                <label>Decoy Target Subnet</label>
                <input type="text" id="decoy_ip" value="10.3.0.20, 10.3.0.30">
            </div>
            <button class="btn btn-red" onclick="runAction('crossfire_attack')">⚡ Launch Indirect Link Flood</button>
            <button class="btn btn-green" onclick="runAction('crossfire_reroute')">🔀 Trigger Dynamic SDN Reroute</button>
        </div>
    </div>

    <div class="console-container">
        <div class="console-header">
            <h3>Terminal Telemetry & Command Output</h3>
            <button class="btn-kill" style="padding:4px 10px; font-size:11px;" onclick="clearLog()">Clear Log</button>
        </div>
        <pre id="log_output">Ready. Select a scenario above to execute on Mininet hosts...</pre>
    </div>

    <script>
        function log(msg) {
            const el = document.getElementById('log_output');
            el.textContent += '\\n[' + new Date().toLocaleTimeString() + '] ' + msg;
            el.scrollTop = el.scrollHeight;
        }
        function clearLog() {
            document.getElementById('log_output').textContent = 'Console cleared.';
        }
        function runAction(action) {
            log('Executing: ' + action + '...');
            fetch('/api/run?action=' + action)
                .then(r => r.json())
                .then(d => {
                    log('Status: ' + d.status + ' | ' + (d.message || d.output || ''));
                })
                .catch(e => log('Error: ' + e));
        }
    </script>
</body>
</html>
"""

class NOCRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == '/' or parsed.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode('utf-8'))
        elif parsed.path == '/api/run':
            qs = parse_qs(parsed.query)
            action = qs.get('action', [''])[0]
            resp = self.execute_scenario(action)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(resp).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def execute_scenario(self, action):
        out = {"status": "success", "action": action}
        
        # Determine python execution path (relative to repo root)
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        traffic_script = os.path.join(base_dir, 'traffic', 'traffic_generator.py')
        orch_script = os.path.join(base_dir, 'controller', 'ptcl_sdn_orchestrator.py')
        
        try:
            if action == 'start_game':
                # Start game server in background, then client
                p1 = subprocess.Popen([sys.executable, traffic_script, '--mode', 'game-server'])
                running_processes['game_server'] = p1
                p2 = subprocess.Popen([sys.executable, traffic_script, '--mode', 'game-client', '--duration', '90'])
                running_processes['game_client'] = p2
                out["message"] = "Game server listening on 10.3.0.10:27015. Game client active."
            elif action == 'rage_dos':
                p = subprocess.Popen([sys.executable, traffic_script, '--mode', 'rage-dos', '--target-ip', '10.3.0.10', '--duration', '45'])
                running_processes['rage_dos'] = p
                out["message"] = "Attacker h_rage launched UDP 27015 flood against game server!"
            elif action == 'rage_defense':
                res = subprocess.run([sys.executable, orch_script, '--trigger-rage-defense'], capture_output=True, text=True)
                out["output"] = res.stdout.strip()
            elif action == 'victim_flood':
                p = subprocess.Popen([sys.executable, traffic_script, '--mode', 'targeted-dos', '--target-ip', '10.2.0.10', '--duration', '45'])
                running_processes['victim_flood'] = p
                out["message"] = "Attacking victim ADSL downlink (10.2.0.10) with 3 Mbps flood!"
            elif action == 'victim_shield':
                res = subprocess.run([sys.executable, orch_script, '--trigger-victim-shield'], capture_output=True, text=True)
                out["output"] = res.stdout.strip()
            elif action == 'crossfire_attack':
                p = subprocess.Popen([sys.executable, traffic_script, '--mode', 'crossfire-attack', '--duration', '45'])
                running_processes['crossfire'] = p
                out["message"] = "Indirect DDoS Active: Saturating s1 <-> s5 transit bottleneck!"
            elif action == 'crossfire_reroute':
                res = subprocess.run([sys.executable, orch_script, '--trigger-crossfire-defense'], capture_output=True, text=True)
                out["output"] = res.stdout.strip()
            elif action == 'stop_all':
                for k, p in list(running_processes.items()):
                    try:
                        p.terminate()
                    except Exception:
                        pass
                running_processes.clear()
                out["message"] = "All background simulations halted."
            else:
                out["status"] = "unknown_action"
        except Exception as e:
            out["status"] = "error"
            out["message"] = str(e)
            
        return out

    def log_message(self, format, *args):
        return # Quiet mode

def start_server():
    server = HTTPServer(('0.0.0.0', PORT), NOCRequestHandler)
    print("="*65)
    print(f" PTCL 2010 SDN NOC WEB CONTROLLER RUNNING ON PORT {PORT}")
    print(f" Access URL: http://localhost:{PORT} (or http://<VM2_IP>:{PORT})")
    print("="*65)
    server.serve_forever()

if __name__ == '__main__':
    start_server()
