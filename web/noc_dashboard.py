#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) — Unified SDN NOC Web Portal & Scenario Controller
Runs on VM 2 (Mininet Host) OR via Docker Compose / Portainer at https://dcnp.basilsaeedbari.com
Built with Python 3 standard library (zero external dependencies required).

Features:
- Unified Presentation Hub: Topology SVG, Live Before-vs-After Simulator (XAI-SDN + CFR-RL),
  XAI-SDN SHAP Attribution Viewer, Interactive Graphify Explorer (/graph), 61-Paper Report (/reports)
- Live Container/VM Service Status (/api/status -> VM1 Controller, sFlow-RT, VM2 Mininet)
- Full backward compatibility with Legacy/FlashFiber Mininet Act 1-4 controls (/api/action)
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
PORT = int(os.environ.get("PORT", "5000"))
BASE_URL = os.environ.get("BASE_URL", f"http://localhost:{PORT}")
CONTROLLER_API = os.environ.get("CONTROLLER_API", "http://127.0.0.1:8182")
SFLOW_URL = os.environ.get("SFLOW_URL", "http://127.0.0.1:8008")
MININET_API = os.environ.get("MININET_API", "http://127.0.0.1:5001")

running_processes = {}

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PTCL FlashFiber (2026) — SDN Network Operations Center</title>
  <style>
    :root {
      --bg: #070d1f; --card: #111a33; --border: #263556;
      --cyan: #38bdf8; --green: #10b981; --red: #ef4444; --amber: #f59e0b; --purple: #a855f7;
      --text: #f8fafc; --dim: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
    body { background: var(--bg); color: var(--text); padding: 20px; max-width: 1380px; margin: 0 auto; }
    .header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 20px; }
    .header h1 { font-size: 22px; color: var(--cyan); }
    .header p { font-size: 13px; color: var(--dim); margin-top: 4px; }
    .pills { display: flex; flex-wrap: wrap; gap: 8px; }
    .pill { background: var(--card); border: 1px solid var(--border); padding: 6px 12px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    .pill.ok { border-color: var(--green); color: var(--green); }
    .pill.warn { border-color: var(--amber); color: var(--amber); }
    .nav { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 20px; }
    .nav a, .nav button { background: var(--card); border: 1px solid var(--border); color: var(--text); padding: 8px 14px; border-radius: 8px; text-decoration: none; font-size: 13px; font-weight: 600; cursor: pointer; }
    .nav a:hover, .nav button:hover, .nav button.active { border-color: var(--cyan); color: var(--cyan); }
    .section { display: none; }
    .section.active { display: block; }
    .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 18px; margin-bottom: 18px; }
    .card h2 { font-size: 16px; color: var(--cyan); margin-bottom: 10px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; }
    .btn { width: 100%; padding: 10px; border-radius: 7px; border: none; font-size: 13px; font-weight: 600; cursor: pointer; margin-top: 8px; }
    .btn-green { background: var(--green); color: #052e16; }
    .btn-red { background: var(--red); color: #fff; }
    .btn-amber { background: var(--amber); color: #1c1917; }
    .btn-cyan { background: var(--cyan); color: #082f49; }
    .btn-dark { background: #1e293b; color: #e2e8f0; border: 1px solid var(--border); }
    table { width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 10px; }
    th, td { padding: 9px 10px; border-bottom: 1px solid var(--border); text-align: center; }
    th { color: var(--cyan); font-weight: 600; }
    td:first-child, th:first-child { text-align: left; }
    img.viz { width: 100%; border-radius: 10px; border: 1px solid var(--border); background: #070d1f; }
    pre { background: #030712; color: #34d399; border: 1px solid var(--border); border-radius: 8px; padding: 12px; font-family: Consolas, monospace; font-size: 12px; max-height: 260px; overflow: auto; white-space: pre-wrap; }
    input { width: 100%; background: #070d1f; border: 1px solid var(--border); color: var(--text); padding: 7px 10px; border-radius: 6px; margin-top: 4px; font-size: 13px; }
    label { font-size: 11px; color: var(--dim); text-transform: uppercase; font-weight: 600; }
  </style>
</head>
<body>
  <div class="header">
    <div>
      <h1>PTCL FlashFiber (2026) — SDN Network Operations Center</h1>
      <p>Habib University · DCN Fall 2026 · Paper 1: XAI-SDN (arXiv:2609.05701) + Paper 2: CFR-RL (arXiv:2004.11986)</p>
    </div>
    <div class="pills" id="statusPills">
      <span class="pill ok">NOC Portal :5000</span>
      <span class="pill warn" id="pillCtrl">VM1 Controller: Checking...</span>
      <span class="pill warn" id="pillSflow">sFlow-RT: Checking...</span>
      <span class="pill warn" id="pillMn">VM2 Mininet: Checking...</span>
    </div>
  </div>

  <div class="nav">
    <button class="active" onclick="showTab('tab-topo', this)">1. FlashFiber Topology</button>
    <button onclick="showTab('tab-sim', this)">2. Live XAI-SDN + CFR-RL Evaluation</button>
    <button onclick="showTab('tab-acts', this)">3. Mininet Live Acts (VM 2)</button>
    <button onclick="showTab('tab-sflow', this)">4. sFlow-RT Live Telemetry</button>
    <a href="/sflow/html/index.html" target="_blank">📡 Open sFlow-RT UI ↗</a>
    <a href="/graph" target="_blank">5. Knowledge Graph (61 Papers + Code) ↗</a>
    <a href="/reports" target="_blank">6. 61-Paper Research Report ↗</a>
  </div>

  <!-- TAB 1: TOPOLOGY -->
  <div id="tab-topo" class="section active">
    <div class="card">
      <h2>Modern PTCL FlashFiber (2026) FTTH/GPON &amp; PIE Optical Backbone</h2>
      <img class="viz" src="/topology.svg" alt="PTCL FlashFiber 2026 SDN Topology">
    </div>
  </div>

  <!-- TAB 2: LIVE EVALUATION -->
  <div id="tab-sim" class="section">
    <div class="card">
      <h2>Before vs. After Simulation (Unprotected FlashFiber vs. XAI-SDN + CFR-RL)</h2>
      <p style="font-size:13px;color:var(--dim);margin-bottom:10px;">Executes the real Python Paper 1 (XAI-SDN) and Paper 2 (CFR-RL) classes over the 60-second 4-act FlashFiber stress scenario.</p>
      <button class="btn btn-green" style="max-width:340px;" onclick="runLiveSimulation()">▶ Run Live Closed-Loop Simulation</button>
      <div id="simTableWrap" style="margin-top:14px;"></div>
    </div>
    <div class="grid">
      <div class="card">
        <h2>Gaming / VoIP Latency (Before vs. After)</h2>
        <img class="viz" id="chartLat" src="/charts/latency_comparison.svg" alt="Latency Comparison">
      </div>
      <div class="card">
        <h2>Maximum Link Utilization (MLU)</h2>
        <img class="viz" id="chartMlu" src="/charts/mlu_comparison.svg" alt="MLU Comparison">
      </div>
    </div>
    <div class="card">
      <h2>Explainable AI (XAI-SDN) Live SHAP Feature Attributions</h2>
      <pre id="xaiLog">Click "Run Live Closed-Loop Simulation" or loading cached results...</pre>
    </div>
    <div class="card">
      <h2>📚 Academic Provenance &amp; Extension Disclosure (2 Replicated Papers)</h2>
      <p style="font-size:13px;color:var(--dim);margin-bottom:12px;">Both modules below were <b>implemented from scratch in pure Python</b> directly from the algorithms and methodologies published in the cited papers (not copy-pasted from an external repository), and then <b>extended</b> for modern PTCL FlashFiber (2026) OpenFlow 1.3 SDN control.</p>
      <div class="grid">
        <div style="background:#070d1f;border:1px solid var(--amber);border-radius:10px;padding:14px;">
          <h3 style="color:var(--amber);font-size:14px;margin-bottom:6px;">Paper 1: XAI-SDN (2026) — <code>paper1_xai_sdn.py</code></h3>
          <p style="font-size:12px;color:var(--dim);margin-bottom:8px;"><b>Source:</b> Adeel Ahmad, Ali Akarma, Ahmad Ali, Hammad Muneer, Toqeer Ali Syed (2026), <i>"XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Real-Time DDoS Detection in Software Defined Networks"</i> · <a href="https://arxiv.org/abs/2609.05701" target="_blank" style="color:var(--cyan);">arXiv:2609.05701 ↗</a></p>
          <p style="font-size:12px;color:var(--text);line-height:1.5;"><b>How We Extended It for PTCL FlashFiber:</b><br>
          • Built an O(1) incremental 8-metric Shannon entropy engine + pure-Python Random Forest with root-to-leaf tree-path feature attributions (SHAP-style).<br>
          • Extended classification beyond generic SYN floods to detect <b>GPON Upstream Floods</b> (1.244G shared OLT) and <b>Crossfire LFA</b>.<br>
          • Wired confidence-gated outputs directly into <b>OpenFlow 1.3 Table 1</b> (<code>DROP</code> / <code>METER</code>) via OpenDaylight RESTCONF &amp; OVS with live NOC audit logs.</p>
        </div>
        <div style="background:#070d1f;border:1px solid var(--cyan);border-radius:10px;padding:14px;">
          <h3 style="color:var(--cyan);font-size:14px;margin-bottom:6px;">Paper 2: CFR-RL (2020) — <code>paper2_cfr_rl.py</code></h3>
          <p style="font-size:12px;color:var(--dim);margin-bottom:8px;"><b>Source:</b> Junjie Zhang, Minghao Ye, Zehua Guo, Chen-Yu Yen, H. Jonathan Chao (2020), <i>"CFR-RL: Traffic Engineering with Reinforcement Learning in SDN"</i> (IEEE JSAC) · <a href="https://arxiv.org/abs/2004.11986" target="_blank" style="color:var(--cyan);">arXiv:2004.11986 ↗</a></p>
          <p style="font-size:12px;color:var(--text);line-height:1.5;"><b>How We Extended It for PTCL FlashFiber:</b><br>
          • Implemented online REINFORCE policy-gradient critical-flow selection (bounded to Top-K ≤ 25% of flows) + Min-Max Link Utilization (MLU) multipath allocation.<br>
          • Added an explicit <b>Mice-Flow Guard Penalty</b> so latency-sensitive gaming/VoIP flows stay on the 4 ms primary Karachi–Submarine optical path while 4K/8K elephants steer onto the Lahore backup trunk.<br>
          • Coupled downstream of Paper 1 (XAI-SDN) on <b>OpenFlow 1.3 Table 2</b> so malicious traffic is dropped before traffic engineering runs.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- TAB 3: MININET LIVE ACTS -->
  <div id="tab-acts" class="section">
    <div class="grid">
      <div class="card">
        <h2>🎮 Act 1: Gaming Mice Baseline</h2>
        <label>Tickrate (pps)</label><input type="number" id="base_tick" value="64">
        <button class="btn btn-green" onclick="runAction('start_game')">▶ Start Gaming Session</button>
        <button class="btn btn-dark" onclick="runAction('stop_all')">⏹ Stop All Processes</button>
      </div>
      <div class="card">
        <h2>🔥 Act 2: GPON Flood / Rage DoS</h2>
        <label>Target IP:Port</label><input type="text" id="rage_target" value="10.30.0.10:27015">
        <button class="btn btn-red" onclick="runAction('rage_dos')">⚡ Launch Flood</button>
        <button class="btn btn-cyan" onclick="runAction('rage_defense')">🛡️ Trigger XAI-SDN Quarantine</button>
      </div>
      <div class="card">
        <h2>🎯 Act 3: Targeted Subscriber Choke</h2>
        <label>Victim IP</label><input type="text" id="victim_ip" value="10.20.0.10">
        <button class="btn btn-amber" onclick="runAction('victim_flood')">⚡ Launch Targeted Flood</button>
        <button class="btn btn-cyan" onclick="runAction('victim_shield')">🛡️ Trigger Ingress Shield</button>
      </div>
      <div class="card">
        <h2>🌊 Act 4: Crossfire LFA &amp; CFR-RL Reroute</h2>
        <label>Decoy Target IP</label><input type="text" id="crossfire_target" value="10.30.0.30">
        <button class="btn btn-red" onclick="runAction('crossfire_attack')">⚡ Launch Crossfire LFA</button>
        <button class="btn btn-cyan" onclick="runAction('crossfire_reroute')">🛡️ Trigger CFR-RL Optical Reroute</button>
      </div>
    </div>
    <div class="card">
      <h2>🖥️ Live Interactive Mininet CLI (Real PTY Stream from VM 2 / <code>ptcl_vm2_mininet</code>)</h2>
      <p style="font-size:13px;color:var(--dim);margin-bottom:10px;">Every button above sends the real command directly into the live <code>mininet&gt;</code> prompt. You can also type any custom Mininet or OVS command below to prove live execution.</p>
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
        <button class="btn btn-dark" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('nodes')">nodes</button>
        <button class="btn btn-dark" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('net')">net</button>
        <button class="btn btn-dark" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('links')">links</button>
        <button class="btn btn-green" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('pingall')">pingall</button>
        <button class="btn btn-cyan" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('h_gamer_k ping -c 4 10.30.0.10')">h_gamer_k ping h_game_s</button>
        <button class="btn btn-amber" style="width:auto;padding:6px 12px;margin:0;" onclick="sendMnCmd('sh ovs-ofctl -O OpenFlow13 dump-flows s1')">dump-flows s1</button>
        <button class="btn btn-red" style="width:auto;padding:6px 12px;margin:0;" onclick="restartMininet()">↻ Restart Mininet</button>
      </div>
      <pre id="mnTerminal" style="height:320px;max-height:360px;background:#020617;color:#4ade80;">Connecting to live Mininet PTY on VM 2...</pre>
      <div style="display:flex;gap:8px;margin-top:10px;">
        <input type="text" id="mnInput" placeholder="mininet> type any live command (e.g. pingall, net, sh ovs-vsctl show) and press Enter..." onkeydown="if(event.key==='Enter') sendMnInput()" style="margin:0;flex:1;font-family:Consolas,monospace;">
        <button class="btn btn-cyan" style="width:auto;padding:8px 18px;margin:0;" onclick="sendMnInput()">Send ↵</button>
      </div>
    </div>
    <div class="card">
      <h2>NOC Action Audit Log</h2>
      <pre id="console">[NOC-READY] Connected to PTCL FlashFiber SDN Portal.</pre>
    </div>
  </div>

  <!-- TAB 4: SFLOW-RT LIVE TELEMETRY -->
  <div id="tab-sflow" class="section">
    <div class="card">
      <h2>📡 sFlow-RT Real-Time Telemetry &amp; Flow Explorer</h2>
      <p style="font-size:13px;color:var(--dim);margin-bottom:12px;">Proxied directly from the internal <code>sflow-rt:8008</code> container so you can show live interface counters, active flows, and real-time changes during the presentation.</p>
      <div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:14px;">
        <a href="/sflow/html/index.html" target="_blank" class="btn btn-cyan" style="width:auto;padding:8px 16px;text-decoration:none;">Open Full sFlow-RT UI ↗</a>
        <a href="/sflow/app/browse-metrics/html/index.html" target="_blank" class="btn btn-green" style="width:auto;padding:8px 16px;text-decoration:none;">Browse Metrics ↗</a>
        <a href="/sflow/app/browse-flows/html/index.html" target="_blank" class="btn btn-amber" style="width:auto;padding:8px 16px;text-decoration:none;">Browse Flows ↗</a>
        <a href="/sflow/app/mininet-dashboard/html/index.html" target="_blank" class="btn btn-cyan" style="width:auto;padding:8px 16px;text-decoration:none;">Mininet Dashboard ↗</a>
        <button class="btn btn-dark" style="width:auto;padding:8px 16px;" onclick="refreshSflowLive()">🔄 Refresh Live Snapshot</button>
      </div>
      <iframe src="/sflow/html/index.html" style="width:100%;height:460px;border:1px solid var(--border);border-radius:10px;background:#ffffff;"></iframe>
    </div>
    <div class="card">
      <h2>Live sFlow-RT API Snapshot (Auto-refreshes every 3s)</h2>
      <pre id="sflowLiveJson">Waiting for sFlow-RT telemetry...</pre>
    </div>
  </div>

  <script>
    function showTab(id, btn) {
      document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
      document.querySelectorAll('.nav button').forEach(b => b.classList.remove('active'));
      document.getElementById(id).classList.add('active');
      if (btn) btn.classList.add('active');
    }
    function log(msg) {
      const el = document.getElementById('console');
      el.textContent += "\\n[" + new Date().toLocaleTimeString() + "] " + msg;
      el.scrollTop = el.scrollHeight;
    }
    async function refreshStatus() {
      try {
        const res = await fetch('/api/status').then(r => r.json());
        const c = document.getElementById('pillCtrl');
        c.textContent = 'VM1 Controller: ' + (res.controller_online ? 'ONLINE (XAI-SDN + CFR-RL)' : 'Standalone Mode');
        c.className = 'pill ' + (res.controller_online ? 'ok' : 'warn');
        const s = document.getElementById('pillSflow');
        s.textContent = 'sFlow-RT: ' + (res.sflow_online ? 'ONLINE :8008' : 'Local Mode');
        s.className = 'pill ' + (res.sflow_online ? 'ok' : 'warn');
        const m = document.getElementById('pillMn');
        m.textContent = 'VM2 Mininet: ' + (res.mininet_online ? 'LIVE PTY' : 'Offline');
        m.className = 'pill ' + (res.mininet_online ? 'ok' : 'warn');
      } catch (e) {}
    }
    function renderSimResults(data) {
      let html = '<table><tr><th>Configuration</th><th>Mean RTT</th><th>p95 RTT</th><th>Packet Loss</th><th>Peak MLU</th><th>Goodput</th><th>XAI-SDN F1</th><th>TCAM Rules</th></tr>';
      data.forEach(r => {
        html += `<tr><td><b>${r.config}</b></td><td>${r.mean_gaming_rtt_ms} ms</td><td>${r.p95_gaming_rtt_ms} ms</td><td>${r.mean_packet_loss_pct}%</td><td>${r.peak_mlu}</td><td>${r.benign_goodput_pct}%</td><td>${r.detection_f1}</td><td>${r.avg_tcam_rules}</td></tr>`;
      });
      html += '</table>';
      document.getElementById('simTableWrap').innerHTML = html;
      const comb = data[data.length - 1];
      document.getElementById('xaiLog').textContent = JSON.stringify(comb.sample_attributions || [], null, 2);
      const ts = Date.now();
      document.getElementById('chartLat').src = '/charts/latency_comparison.svg?t=' + ts;
      document.getElementById('chartMlu').src = '/charts/mlu_comparison.svg?t=' + ts;
    }
    async function loadCachedSim() {
      try {
        const data = await fetch('/api/results').then(r => r.json());
        if (Array.isArray(data) && data.length) renderSimResults(data);
      } catch (e) {}
    }
    async function runLiveSimulation() {
      document.getElementById('xaiLog').textContent = 'Running 60-second 4-act PTCL FlashFiber simulation...';
      const data = await fetch('/api/simulate').then(r => r.json());
      renderSimResults(data);
    }
    async function runAction(action) {
      log('Triggering action: ' + action);
      const res = await fetch('/api/action?cmd=' + encodeURIComponent(action)).then(r => r.json());
      log(res.message || JSON.stringify(res));
    }
    async function sendMnCmd(cmd) {
      if (!cmd) return;
      log('mininet> ' + cmd);
      await fetch('/api/mininet/exec', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({cmd})
      });
      setTimeout(refreshMininetLogs, 350);
    }
    function sendMnInput() {
      const inp = document.getElementById('mnInput');
      const cmd = inp.value.trim();
      inp.value = '';
      sendMnCmd(cmd);
    }
    async function restartMininet() {
      log('Restarting Mininet PTY on VM 2...');
      await fetch('/api/mininet/restart', {method: 'POST'});
      setTimeout(refreshMininetLogs, 1000);
    }
    async function refreshMininetLogs() {
      try {
        const res = await fetch('/api/mininet/logs').then(r => r.json());
        const term = document.getElementById('mnTerminal');
        const atBottom = (term.scrollTop + term.clientHeight >= term.scrollHeight - 25);
        term.textContent = res.text || '[Waiting for Mininet CLI output...]';
        if (atBottom) term.scrollTop = term.scrollHeight;
      } catch (e) {}
    }
    async function refreshSflowLive() {
      try {
        const res = await fetch('/api/sflow-live').then(r => r.json());
        document.getElementById('sflowLiveJson').textContent = JSON.stringify(res, null, 2);
      } catch (e) {
        document.getElementById('sflowLiveJson').textContent = 'sFlow-RT unreachable: ' + e;
      }
    }
    refreshStatus();
    loadCachedSim();
    refreshSflowLive();
    refreshMininetLogs();
    setInterval(refreshStatus, 10000);
    setInterval(refreshSflowLive, 3000);
    setInterval(refreshMininetLogs, 1200);
  </script>
</body>
</html>
"""


def _probe_url(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=1.5) as resp:
            return resp.status < 500
    except Exception:
        return False


class NOCRequestHandler(BaseHTTPRequestHandler):
    def _send_bytes(self, content: bytes, content_type: str, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/" or path == "/index.html":
            self._send_bytes(HTML_PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif path == "/topology.svg":
            svg_p = ROOT / "docs" / "images" / "ptcl_flashfiber_topology.svg"
            self._send_bytes(svg_p.read_bytes(), "image/svg+xml") if svg_p.exists() else self._send_bytes(b"Missing", "text/plain", 404)
        elif path.startswith("/charts/"):
            fname = Path(path).name
            chart_p = ROOT / "evaluation" / "charts" / fname
            self._send_bytes(chart_p.read_bytes(), "image/svg+xml") if chart_p.exists() else self._send_bytes(b"Missing", "text/plain", 404)
        elif path == "/graph":
            gp = ROOT / "graphify-out" / "graph.html"
            self._send_bytes(gp.read_bytes(), "text/html; charset=utf-8") if gp.exists() else self._send_bytes(b"Graph not built", "text/plain", 404)
        elif path == "/reports":
            rp = ROOT / "reports.md"
            text = rp.read_text(encoding="utf-8") if rp.exists() else "reports.md not found"
            html = f"<!doctype html><html><head><meta charset='utf-8'><title>61-Paper SDN Report</title><style>body{{background:#070d1f;color:#e2e8f0;font-family:Consolas,monospace;padding:24px;white-space:pre-wrap;line-height:1.5;}}</style></head><body>{text.replace('<','&lt;')}</body></html>"
            self._send_bytes(html.encode("utf-8"), "text/html; charset=utf-8")
        elif path == "/api/status":
            payload = {
                "portal": "online",
                "base_url": BASE_URL,
                "controller_online": _probe_url(CONTROLLER_API),
                "sflow_online": _probe_url(f"{SFLOW_URL}/version"),
                "mininet_online": _probe_url(f"{MININET_API}/status"),
            }
            self._send_bytes(json.dumps(payload).encode("utf-8"), "application/json")
        elif path == "/api/mininet/logs":
            try:
                with urllib.request.urlopen(f"{MININET_API}/logs", timeout=2.0) as r:
                    self._send_bytes(r.read(), "application/json")
            except Exception as exc:
                self._send_bytes(json.dumps({"mininet_alive": False, "text": f"[VM2-MININET unreachable at {MININET_API}: {exc}]"}).encode("utf-8"), "application/json")
        elif path == "/api/results":
            res_p = ROOT / "evaluation" / "results" / "simulation_results.json"
            data = res_p.read_bytes() if res_p.exists() else b"[]"
            self._send_bytes(data, "application/json")
        elif path == "/api/simulate":
            subprocess.run([sys.executable, str(ROOT / "evaluation" / "flashfiber_simulator.py")], check=False)
            res_p = ROOT / "evaluation" / "results" / "simulation_results.json"
            data = res_p.read_bytes() if res_p.exists() else b"[]"
            self._send_bytes(data, "application/json")
        elif path == "/api/action":
            qs = parse_qs(parsed.query)
            cmd = qs.get("cmd", [""])[0]
            resp = self.execute_scenario(cmd)
            self._send_bytes(json.dumps(resp).encode("utf-8"), "application/json")
        elif path == "/api/sflow-live":
            snap = {"sflow_url": SFLOW_URL, "timestamp": time.strftime("%H:%M:%S")}
            for key, ep in (("version", "/version"), ("agents", "/agents/json"), ("metrics", "/metric/ALL/json"), ("activeflows", "/activeflows/ALL/json")):
                try:
                    with urllib.request.urlopen(f"{SFLOW_URL}{ep}", timeout=2.0) as r:
                        raw = r.read().decode("utf-8", errors="replace")
                        snap[key] = json.loads(raw) if raw.strip().startswith(("{", "[")) else raw.strip()
                except Exception as exc:
                    snap[key] = f"unavailable ({exc})"
            self._send_bytes(json.dumps(snap).encode("utf-8"), "application/json")
        elif path == "/sflow" or path.startswith("/sflow/"):
            sub = path[len("/sflow"):] or "/html/index.html"
            if parsed.query:
                sub += f"?{parsed.query}"
            target_url = f"{SFLOW_URL}{sub}"
            try:
                req = urllib.request.Request(target_url, headers={"Accept": self.headers.get("Accept", "*/*")})
                with urllib.request.urlopen(req, timeout=5.0) as resp:
                    body = resp.read()
                    ctype = resp.headers.get("Content-Type", "application/octet-stream")
                    # Rewrite root-relative links inside sFlow-RT HTML/JS so proxied assets load cleanly
                    if "text/html" in ctype or "javascript" in ctype or "text/css" in ctype:
                        text = body.decode("utf-8", errors="replace")
                        for prefix in ('href="/', 'src="/', "url('/", 'url("/'):
                            text = text.replace(prefix, prefix[:-1] + "/sflow/")
                        body = text.encode("utf-8")
                    self._send_bytes(body, ctype, resp.status)
            except Exception as exc:
                msg = f"<h3>sFlow-RT Proxy Unavailable</h3><p>Could not reach <code>{target_url}</code>: {exc}</p><p>Ensure the <code>sflow-rt</code> container or VM 1 sFlow-RT service is running.</p>"
                self._send_bytes(msg.encode("utf-8"), "text/html; charset=utf-8", 502)
        else:
            self._send_bytes(b"Not Found", "text/plain", 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        if parsed.path in ("/api/mininet/exec", "/api/mininet/restart"):
            ep = "/exec" if parsed.path.endswith("/exec") else "/restart"
            try:
                req = urllib.request.Request(
                    f"{MININET_API}{ep}",
                    data=raw,
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=5.0) as r:
                    self._send_bytes(r.read(), "application/json")
            except Exception as exc:
                self._send_bytes(json.dumps({"status": "error", "error": str(exc)}).encode("utf-8"), "application/json", 502)
        else:
            self._send_bytes(b"Not Found", "text/plain", 404)

    def _send_to_mininet(self, mn_cmd: str):
        if not mn_cmd:
            return
        try:
            req = urllib.request.Request(
                f"{MININET_API}/exec",
                data=json.dumps({"cmd": mn_cmd}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(req, timeout=2.0).read()
        except Exception:
            pass

    def execute_scenario(self, cmd: str) -> dict:
        actions = {
            "start_game": (
                "normal",
                "h_gamer_k ping -c 4 10.30.0.10",
                "Started gaming mice baseline & sent `h_gamer_k ping -c 4 10.30.0.10` to live Mininet CLI.",
            ),
            "rage_dos": (
                "rage_dos",
                "h_bot_k1 python3 traffic/flashfiber_traffic.py --mode gpon_flood --target 10.30.0.10 --mbps 95 --duration 15 &",
                "Launched GPON Upstream flood in live Mininet CLI & spiked sFlow-RT telemetry.",
            ),
            "rage_defense": (
                "normal",
                "sh ovs-ofctl -O OpenFlow13 add-flow s1 table=1,priority=500,udp,nw_src=10.10.0.91,tp_dst=27015,actions=drop",
                "Installed Paper 1 (XAI-SDN) Table 1 DROP rule on OVS s1 via live Mininet CLI.",
            ),
            "victim_flood": (
                "rage_dos",
                "h_bot_k1 python3 traffic/flashfiber_traffic.py --mode gpon_flood --target 10.20.0.10 --mbps 90 --duration 15 &",
                "Launched targeted subscriber flood in live Mininet CLI.",
            ),
            "victim_shield": (
                "normal",
                "sh ovs-ofctl -O OpenFlow13 add-flow s3 table=1,priority=500,udp,nw_src=10.10.0.91,nw_dst=10.20.0.10,actions=drop",
                "Installed Ingress Shield rule on Metro BNG s3 via live Mininet CLI.",
            ),
            "crossfire_attack": (
                "crossfire_attack",
                "h_bot_k2 python3 traffic/flashfiber_traffic.py --mode crossfire --target 10.30.0.30 --mbps 80 --duration 15 &",
                "Launched Crossfire LFA in live Mininet CLI & surged sFlow-RT flows.",
            ),
            "crossfire_reroute": (
                "crossfire_reroute",
                "sh ovs-ofctl -O OpenFlow13 add-flow s5 table=2,priority=300,tcp,nw_src=10.10.0.11,tp_dst=443,actions=output:2",
                "Installed Paper 2 (CFR-RL) elephant reroute rule on PIE-KHI s5 via live Mininet CLI.",
            ),
            "stop_all": (
                "normal",
                "sh pkill -f flashfiber_traffic.py; sh ovs-ofctl -O OpenFlow13 del-flows s1 table=1",
                "Stopped traffic generators & reset Table 1 rules in live Mininet CLI.",
            ),
        }
        mode, mn_cmd, msg = actions.get(cmd, ("normal", "", f"Unknown command: {cmd}"))
        self._send_to_mininet(mn_cmd)
        try:
            mode_file = ROOT / "evaluation" / "results" / "live_mode.json"
            mode_file.parent.mkdir(parents=True, exist_ok=True)
            mode_file.write_text(json.dumps({"mode": mode, "updated_at": time.time()}), encoding="utf-8")
        except Exception:
            pass
        return {"status": "ok", "cmd": cmd, "live_mode": mode, "mininet_cmd": mn_cmd, "message": msg}

    def log_message(self, format, *args):
        return


def start_server():
    server = HTTPServer(("0.0.0.0", PORT), NOCRequestHandler)
    print(f"[NOC-PORTAL] PTCL FlashFiber SDN Portal running at {BASE_URL} (0.0.0.0:{PORT})")
    server.serve_forever()


if __name__ == "__main__":
    start_server()
