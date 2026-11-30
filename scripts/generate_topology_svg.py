#!/usr/bin/env python3
"""
Generates the high-resolution dark-mode SVG topology diagram for PTCL FlashFiber (2026)
SDN-Enabled Architecture at docs/images/ptcl_flashfiber_topology.svg.
"""

from pathlib import Path

OUT = Path("docs/images/ptcl_flashfiber_topology.svg")


def generate_svg():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="680" viewBox="0 0 1160 680">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070d1f"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="ctrlGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#172554"/>
    </linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
    <marker id="arrowCyan" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
    </marker>
  </defs>

  <!-- Background -->
  <rect width="1160" height="680" fill="url(#bgGrad)" rx="14"/>

  <!-- Title Bar -->
  <text x="580" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="21" font-weight="bold" text-anchor="middle">PTCL FlashFiber (2026) — Modern SDN-Enabled FTTH/GPON &amp; PIE Optical Backbone Topology</text>
  <text x="580" y="55" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" text-anchor="middle">OpenFlow 1.3 Multi-Table Data Plane (OVS s1–s7) · External SDN Control Plane (OpenDaylight + sFlow-RT) · Paper 1: XAI-SDN · Paper 2: CFR-RL</text>

  <!-- CONTROL PLANE BOX -->
  <rect x="40" y="74" width="1080" height="118" rx="12" fill="url(#ctrlGrad)" stroke="#38bdf8" stroke-width="1.6" filter="url(#shadow)"/>
  <text x="60" y="96" fill="#38bdf8" font-family="Segoe UI, Arial" font-size="13" font-weight="bold">EXTERNAL SDN CONTROL &amp; INTELLIGENCE PLANE (VM 1 / Docker Control Stack)</text>

  <!-- Control Plane Cards -->
  <rect x="60" y="108" width="225" height="68" rx="8" fill="#0f172a" stroke="#0ea5e9" stroke-width="1.2"/>
  <text x="172" y="130" fill="#e0f2fe" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">OpenDaylight (ODL)</text>
  <text x="172" y="148" fill="#94a3b8" font-family="Consolas, monospace" font-size="11" text-anchor="middle">OpenFlow 1.3 :6653</text>
  <text x="172" y="164" fill="#38bdf8" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">RESTCONF API :8181</text>

  <rect x="305" y="108" width="225" height="68" rx="8" fill="#0f172a" stroke="#a855f7" stroke-width="1.2"/>
  <text x="417" y="130" fill="#f3e8ff" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">sFlow-RT Telemetry</text>
  <text x="417" y="148" fill="#94a3b8" font-family="Consolas, monospace" font-size="11" text-anchor="middle">Collector UDP :6343</text>
  <text x="417" y="164" fill="#c084fc" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">REST Metrics :8008</text>

  <rect x="550" y="108" width="265" height="68" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.4"/>
  <text x="682" y="129" fill="#fef3c7" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" text-anchor="middle">Paper 1: XAI-SDN (arXiv:2609.05701)</text>
  <text x="682" y="146" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11" text-anchor="middle">O(1) 8-Entropy + RF + SHAP Attribution</text>
  <text x="682" y="163" fill="#fbbf24" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Table 1: Surgical DROP / METER</text>

  <rect x="835" y="108" width="265" height="68" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.4"/>
  <text x="967" y="129" fill="#d1fae5" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" text-anchor="middle">Paper 2: CFR-RL (arXiv:2004.11986)</text>
  <text x="967" y="146" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11" text-anchor="middle">RL Top-K Critical Elephant Selector</text>
  <text x="967" y="163" fill="#34d399" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Table 2: Min-MLU Optical Reroute</text>

  <!-- Control-to-Data Plane Dashed Channels -->
  <line x1="250" y1="192" x2="250" y2="232" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#arrowCyan)"/>
  <line x1="580" y1="192" x2="580" y2="232" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#arrowCyan)"/>
  <line x1="910" y1="192" x2="910" y2="232" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#arrowCyan)"/>
  <text x="580" y="218" fill="#38bdf8" font-family="Consolas, monospace" font-size="11" text-anchor="middle">OpenFlow 1.3 Flow-Mods (Southbound) ↕ sFlow v5 Samples (Northbound)</text>

  <!-- DATA PLANE CONTAINER -->
  <rect x="40" y="234" width="1080" height="378" rx="12" fill="#0b132b" stroke="#334155" stroke-width="1.5"/>
  <text x="60" y="256" fill="#94a3b8" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold">DATA PLANE — MININET + OPEN VSWITCH (VM 2 / Privileged Docker Container · 1:10 Bandwidth Scaling)</text>

  <!-- COLUMN 1: FLASHFIBER ONT SUBSCRIBERS -->
  <!-- Karachi ONTs -->
  <rect x="58" y="274" width="205" height="156" rx="9" fill="#131c36" stroke="#475569" stroke-width="1.2"/>
  <text x="160" y="294" fill="#38bdf8" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" text-anchor="middle">Karachi FlashFiber (10.10.0.0/24)</text>
  <text x="70" y="314" fill="#10b981" font-family="Consolas, monospace" font-size="11">● h_gamer_k (.10) 250M Mice</text>
  <text x="70" y="333" fill="#cbd5e1" font-family="Consolas, monospace" font-size="11">● h_4k_k    (.11) 1G 4K Video</text>
  <text x="70" y="352" fill="#cbd5e1" font-family="Consolas, monospace" font-size="11">● h_cloud_k (.12) 1G Backup</text>
  <text x="70" y="374" fill="#ef4444" font-family="Consolas, monospace" font-size="11">▲ h_bot_k1  (.91) 1G GPON Flood</text>
  <text x="70" y="393" fill="#f59e0b" font-family="Consolas, monospace" font-size="11">▲ h_bot_k2  (.92) Crossfire Bot</text>
  <text x="70" y="416" fill="#64748b" font-family="Segoe UI, Arial" font-size="10">Access: 50–100M scaled (2–3ms)</text>

  <!-- Lahore ONTs -->
  <rect x="58" y="454" width="205" height="136" rx="9" fill="#131c36" stroke="#475569" stroke-width="1.2"/>
  <text x="160" y="474" fill="#38bdf8" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" text-anchor="middle">Lahore FlashFiber (10.20.0.0/24)</text>
  <text x="70" y="496" fill="#10b981" font-family="Consolas, monospace" font-size="11">● h_voip_l  (.10) 250M VoIP</text>
  <text x="70" y="516" fill="#cbd5e1" font-family="Consolas, monospace" font-size="11">● h_4k_l    (.11) 1G 4K Video</text>
  <text x="70" y="538" fill="#f59e0b" font-family="Consolas, monospace" font-size="11">▲ h_bot_l1  (.91) Crossfire Bot</text>
  <text x="70" y="574" fill="#64748b" font-family="Segoe UI, Arial" font-size="10">Access: 50–100M scaled (2–3ms)</text>

  <!-- COLUMN 2: GPON OLTs -->
  <rect x="305" y="314" width="118" height="72" rx="10" fill="#1e293b" stroke="#f59e0b" stroke-width="2" filter="url(#shadow)"/>
  <text x="364" y="339" fill="#fef3c7" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s1: KHI-OLT</text>
  <text x="364" y="356" fill="#fbbf24" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">GPON 1:32 Split</text>
  <text x="364" y="373" fill="#94a3b8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">XAI-SDN Edge</text>

  <rect x="305" y="486" width="118" height="72" rx="10" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6" filter="url(#shadow)"/>
  <text x="364" y="511" fill="#e0f2fe" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s2: LHR-OLT</text>
  <text x="364" y="528" fill="#38bdf8" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">GPON 1:32 Split</text>
  <text x="364" y="545" fill="#94a3b8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">XAI-SDN Edge</text>

  <!-- COLUMN 3: METRO BNG / PE -->
  <rect x="492" y="314" width="118" height="72" rx="10" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6" filter="url(#shadow)"/>
  <text x="551" y="339" fill="#e0f2fe" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s3: KHI-BNG</text>
  <text x="551" y="356" fill="#94a3b8" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Metro PE / BRAS</text>
  <text x="551" y="373" fill="#38bdf8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">Tables 0–3</text>

  <rect x="492" y="486" width="118" height="72" rx="10" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6" filter="url(#shadow)"/>
  <text x="551" y="511" fill="#e0f2fe" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s4: LHR-BNG</text>
  <text x="551" y="528" fill="#94a3b8" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Metro PE / BRAS</text>
  <text x="551" y="545" fill="#38bdf8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">Tables 0–3</text>

  <!-- COLUMN 4: PIE OPTICAL CORE -->
  <rect x="678" y="314" width="124" height="72" rx="10" fill="#172554" stroke="#10b981" stroke-width="2" filter="url(#shadow)"/>
  <text x="740" y="339" fill="#d1fae5" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s5: PIE-KHI</text>
  <text x="740" y="356" fill="#34d399" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Optical Core P</text>
  <text x="740" y="373" fill="#cbd5e1" font-family="Consolas, monospace" font-size="10" text-anchor="middle">CFR-RL Pivot</text>

  <rect x="678" y="486" width="124" height="72" rx="10" fill="#172554" stroke="#10b981" stroke-width="1.6" filter="url(#shadow)"/>
  <text x="740" y="511" fill="#d1fae5" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s6: PIE-LHR</text>
  <text x="740" y="528" fill="#34d399" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Optical Core P</text>
  <text x="740" y="545" fill="#cbd5e1" font-family="Consolas, monospace" font-size="10" text-anchor="middle">Backup Transit</text>

  <!-- COLUMN 5: SUBMARINE & CDN GATEWAY + SERVERS -->
  <rect x="898" y="396" width="202" height="170" rx="10" fill="#131c36" stroke="#a855f7" stroke-width="1.8" filter="url(#shadow)"/>
  <text x="999" y="418" fill="#e9d5ff" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" text-anchor="middle">s7: GW-SUB (10.30.0.0/24)</text>
  <text x="999" y="435" fill="#c084fc" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">SEA-ME-WE / PEACE / CDN</text>
  <line x1="912" y1="446" x2="1086" y2="446" stroke="#334155"/>
  <text x="914" y="468" fill="#10b981" font-family="Consolas, monospace" font-size="11">● h_game_s (.10) UDP 27015</text>
  <text x="914" y="490" fill="#cbd5e1" font-family="Consolas, monospace" font-size="11">● h_cdn_p  (.20) 4K Primary</text>
  <text x="914" y="512" fill="#cbd5e1" font-family="Consolas, monospace" font-size="11">● h_cdn_a  (.21) 4K Mirror</text>
  <text x="914" y="534" fill="#ef4444" font-family="Consolas, monospace" font-size="11">▲ h_decoy  (.30) LFA Target</text>
  <text x="914" y="555" fill="#64748b" font-family="Segoe UI, Arial" font-size="10">Server Links: 500M scaled (1ms)</text>

  <!-- LINKS & LABELS -->
  <!-- ONT -> OLT -->
  <line x1="263" y1="350" x2="305" y2="350" stroke="#94a3b8" stroke-width="2.2"/>
  <line x1="263" y1="522" x2="305" y2="522" stroke="#94a3b8" stroke-width="2.2"/>

  <!-- OLT -> BNG (GPON Shared Upstream Bottleneck!) -->
  <line x1="423" y1="350" x2="492" y2="350" stroke="#ef4444" stroke-width="3"/>
  <text x="457" y="336" fill="#fca5a5" font-family="Consolas, monospace" font-size="10" text-anchor="middle">1.244G Up</text>
  <text x="457" y="366" fill="#ef4444" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" text-anchor="middle">BOTTLENECK 1</text>

  <line x1="423" y1="522" x2="492" y2="522" stroke="#38bdf8" stroke-width="2.2"/>
  <text x="457" y="512" fill="#94a3b8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">1.244G Up</text>

  <!-- BNG -> PIE -->
  <line x1="610" y1="350" x2="678" y2="350" stroke="#38bdf8" stroke-width="2.4"/>
  <text x="644" y="340" fill="#94a3b8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">25G (3ms)</text>
  <line x1="610" y1="522" x2="678" y2="522" stroke="#38bdf8" stroke-width="2.4"/>
  <text x="644" y="512" fill="#94a3b8" font-family="Consolas, monospace" font-size="10" text-anchor="middle">25G (3ms)</text>

  <!-- PIE-KHI <-> PIE-LHR Inter-city Trunk -->
  <line x1="740" y1="386" x2="740" y2="486" stroke="#10b981" stroke-width="2.6" stroke-dasharray="6,3"/>
  <text x="748" y="432" fill="#34d399" font-family="Consolas, monospace" font-size="10">30G PIE</text>
  <text x="748" y="446" fill="#34d399" font-family="Consolas, monospace" font-size="10">14ms Trunk</text>

  <!-- PIE-KHI -> GW-SUB Primary Critical Trunk (Crossfire Target) -->
  <line x1="802" y1="350" x2="898" y2="430" stroke="#ef4444" stroke-width="3" marker-end="url(#arrowRed)"/>
  <text x="866" y="366" fill="#fca5a5" font-family="Consolas, monospace" font-size="10" text-anchor="middle">Primary 20G (4ms)</text>
  <text x="866" y="380" fill="#ef4444" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" text-anchor="middle">CROSSFIRE TARGET</text>

  <!-- PIE-LHR -> GW-SUB Secondary CFR-RL Backup Trunk -->
  <line x1="802" y1="522" x2="898" y2="495" stroke="#10b981" stroke-width="2.8" stroke-dasharray="7,3" marker-end="url(#arrowGreen)"/>
  <text x="854" y="536" fill="#34d399" font-family="Consolas, monospace" font-size="10" text-anchor="middle">CFR-RL Alt 20G (16ms)</text>

  <!-- Legend Footer -->
  <rect x="40" y="624" width="1080" height="40" rx="8" fill="#131c36" stroke="#334155"/>
  <circle cx="68" cy="644" r="5" fill="#10b981"/>
  <text x="80" y="648" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11.5">Legitimate Mice / CFR-RL Backup Path</text>
  <circle cx="315" cy="644" r="5" fill="#ef4444"/>
  <text x="327" y="648" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11.5">Attack Vector / Bottleneck Link</text>
  <circle cx="535" cy="644" r="5" fill="#f59e0b"/>
  <text x="547" y="648" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11.5">XAI-SDN Edge Enforcement (Table 1)</text>
  <circle cx="780" cy="644" r="5" fill="#38bdf8"/>
  <text x="792" y="648" fill="#cbd5e1" font-family="Segoe UI, Arial" font-size="11.5">OpenFlow 1.3 Control / sFlow Telemetry</text>
</svg>
"""
    OUT.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT} ({len(svg):,} bytes)")


if __name__ == "__main__":
    generate_svg()
