# Complete Content to Add & Refine for the DCN Fall 2026 Project Report

> **Team:** Maaz Haris (`mh09633`), Basil Saeed Bari (`aa09838`), Alishba Chipa (`ac09507`)  
> **Instructor:** Dr. Faraz Hyder · Habib University (Fall 2026)  
> **Purpose:** Everything needed to complete your LaTeX Project Report — trimming unnecessary bloat (like the 61-paper catalog/graphify stats) while adding all missing rubric-critical technical sections, tables, methodology disclosures, screenshot placements, and references.

---

## PART A: Quick Fixes to Your Existing Draft (Pages 1–15)

Before adding new sections, fix these **7 concrete issues** spotted in the current PDF:

1. **Page 4 (Section 1.2) — Margin Overflow:** The inline pipeline (`Mininet Topology -> ... -> Telemetry & AI Logic ->`) overflows off the right margin. Wrap it in `\resizebox{\textwidth}{!}{...}` or split across two centered lines.
2. **Pages 4–6 (Section 2) — Trim Unnecessary 61-Paper / Graphify Bloat:** Remove Table 1 (61-paper domain breakdown) and the `286 nodes and 595 edges` graphify paragraph. Replace Section 2 with a concise **Background & Motivation for Selected Approaches** (3–4 paragraphs explaining why static rate thresholds and global ECMP/rerouting fail on high-speed FTTH, leading directly to **XAI-SDN** and **CFR-RL**).
3. **Page 7 (Section 3.1) — Subnet Mask Mismatch:** Change `10.10.0.0/24`, `10.20.0.0/24`, `10.30.0.0/24` to **`10.10.0.x/8`, `10.20.0.x/8`, `10.30.0.x/8`** (flat `/8` Layer-2 SDN fabric with STP enabled on the `s5–s6–s7` ring, matching `topology/ptcl_flashfiber_topo.py` so `pingall` works with 0% loss without an external L3 router).
4. **Page 8 (Figure 1) — Overlapping TikZ Labels & Link Speed:** Fix the overlapping text around `s5`, `s6`, and `s7` (`Primary 20G`, `CFR-RL Alt 20G`), add the missing hosts (`h_cloud_k`, `h_bot_k2`, `h_cdn_a`), and change `10G` on BNG→PIE links to **`25G`** (scaled `250 Mbps` in code). *(Alternatively, embed our clean pre-rendered `docs/images/ptcl_flashfiber_topology.svg` converted to PDF/PNG.)*
5. **Page 12 (Table 2) — Right-Margin Overflow:** The `XAI F1` and `TCAM` columns clip off the right edge. Wrap the `tabular` in `\resizebox{\textwidth}{!}{...}` or reduce `\tabcolsep`.
6. **Page 14 (Section 5.4) — Rule Priority:** Change `Priority 200` in the sample log box to **`Priority 500`** (matches `controller/ptcl_flashfiber_orchestrator.py`: Table 1 security rules = priority `500`, Table 2 CFR-RL rules = priority `300`).
7. **Page 15 (Section 6) — Framework Correction:** Change `Flask real-time command center` to **`Python 3 standard-library HTTP server (zero external framework dependencies)`**, and mention the optional `opendaylight` Docker profile (`--profile odl`) and Caddy HTTPS reverse proxy at `https://dcnp.basilsaeedbari.com`.

---

## PART B: Missing Content to Add (Copy-Paste Ready)

---

### ADD 1: Abstract *(Insert right before the Table of Contents)*

#### Abstract
Modern Fiber-to-the-Home (FTTH/GPON) broadband services such as PTCL FlashFiber deliver up to 1 Gbps residential access, yet higher access speeds do not eliminate network congestion or Distributed Denial-of-Service (DDoS) vulnerability. Instead, shared 1.244 Gbps GPON upstream splitters, high-amplification residential botnets executing indirect Crossfire Link-Flooding Attacks (LFA), and Broadband Network Gateway (BNG) elephant-flow microbursts shift and intensify failure points across the access and optical core layers. This project designs, implements, and evaluates a closed-loop Software-Defined Networking (SDN) orchestration platform following the pipeline: *Mininet Topology $\rightarrow$ OpenFlow 1.3 Switches $\rightarrow$ External SDN Controller $\rightarrow$ Telemetry & AI Monitoring Logic $\rightarrow$ Network Control Action $\rightarrow$ Performance Evaluation*. We emulate a 7-switch, 12-host PTCL FlashFiber hierarchy spanning Karachi, Lahore, and an international Submarine/CDN Gateway with real-time RFC 3176 sFlow-RT telemetry. From first principles, we implement and extend two complementary academic frameworks in pure Python: **XAI-SDN** (Ahmad et al., 2026) for $\mathcal{O}(1)$ rolling 8-metric Shannon entropy DDoS detection with explainable SHAP-style feature attributions, and **CFR-RL** (Zhang et al., 2020) for online reinforcement-learning critical elephant-flow rerouting to minimize Maximum Link Utilization (MLU). Across a 60-second four-act stress benchmark, the combined architecture reduces mean gaming/VoIP latency by **87.4%** ($444.88\text{ ms} \rightarrow 55.94\text{ ms}$), cuts packet loss by **99.2%** ($51.57\% \rightarrow 0.39\%$), lowers Peak MLU by **57.7%** ($2.20 \rightarrow 0.93$), preserves **99.6%** of legitimate subscriber goodput with zero false positives ($\text{F1} = 1.0000$), and requires an average of only **2.42 OpenFlow TCAM rules** per switch.

---

### ADD 2: Complete Topology Addressing, Switch & Link Specification Tables *(Insert in Section 3.1)*

To ensure complete reproducibility and unambiguous mapping across Mininet, Open vSwitch, sFlow-RT, and the live NOC portal, Tables X and Y specify all 7 switches, 12 hosts, and 19 links in `topology/ptcl_flashfiber_topo.py`.

#### Table X: PTCL FlashFiber (2026) Switch & Host Inventory (Consistent Across All Interfaces)

| Node ID | Layer / Role | IP Address / DPID | Connected Switch / Region | Traffic Profile / Threat Role |
| :--- | :--- | :--- | :--- | :--- |
| **`s1`** | Karachi GPON OLT (`KHI-OLT`) | DPID `0x01` · Agent `10.0.0.1` | Karachi Access Edge | 1:32/1:64 optical splitter; XAI-SDN Table 1 enforcement |
| **`s2`** | Lahore GPON OLT (`LHR-OLT`) | DPID `0x02` · Agent `10.0.0.2` | Lahore Access Edge | 1:32/1:64 optical splitter; XAI-SDN Table 1 enforcement |
| **`s3`** | Karachi Metro BNG (`KHI-BNG`) | DPID `0x03` · Agent `10.0.0.3` | Karachi Aggregation | OpenFlow 1.3 Tables 0–3; East-West Ingress Shield |
| **`s4`** | Lahore Metro BNG (`LHR-BNG`) | DPID `0x04` · Agent `10.0.0.4` | Lahore Aggregation | OpenFlow 1.3 Tables 0–3 |
| **`s5`** | PIE Karachi Core (`PIE-KHI`) | DPID `0x05` · Agent `10.0.0.5` | National Optical Core | STP enabled; CFR-RL Table 2 elephant-steering pivot |
| **`s6`** | PIE Lahore Core (`PIE-LHR`) | DPID `0x06` · Agent `10.0.0.6` | National Optical Core | STP enabled; Secondary optical backup transit |
| **`s7`** | Submarine & CDN GW (`GW-SUB`) | DPID `0x07` · Agent `10.0.0.7` | International / DC Edge | STP enabled; SEA-ME-WE / PEACE / Local CDN peering |
| **`h_gamer_k`** | Karachi Residential ONT | `10.10.0.10/8` | `s1` (Karachi) | Legitimate 64-tick gaming mice flow (UDP 27015, SLA $<35\text{ ms}$) |
| **`h_4k_k`** | Karachi Residential ONT | `10.10.0.11/8` | `s1` (Karachi) | Legitimate 4K/8K streaming elephant flow (TCP 443) |
| **`h_cloud_k`** | Karachi Residential ONT | `10.10.0.12/8` | `s1` (Karachi) | Legitimate cloud backup elephant flow (TCP 8080) |
| **`h_bot_k1`** | Compromised 1G ONT (Bot) | `10.10.0.91/8` | `s1` (Karachi) | Launches Act 2 GPON Upstream Flood & Act 3 Lateral Flood |
| **`h_bot_k2`** | Compromised 250M ONT (Bot) | `10.10.0.92/8` | `s1` (Karachi) | Launches Act 4 Crossfire LFA toward `h_decoy` |
| **`h_voip_l`** | Lahore Residential ONT | `10.20.0.10/8` | `s2` (Lahore) | Legitimate VoIP/Telehealth mice flow (UDP 5060); Act 3 victim |
| **`h_4k_l`** | Lahore Residential ONT | `10.20.0.11/8` | `s2` (Lahore) | Legitimate 4K streaming elephant flow (TCP 443) |
| **`h_bot_l1`** | Compromised 1G ONT (Bot) | `10.20.0.91/8` | `s2` (Lahore) | Coordinated Act 4 Crossfire LFA bot |
| **`h_game_s`** | Regional Game Server | `10.30.0.10/8` | `s7` (`GW-SUB`) | UDP 27015 game echo server (latency measurement target) |
| **`h_cdn_p`** | Primary 4K CDN Server | `10.30.0.20/8` | `s7` (`GW-SUB`) | Primary media/HTTP origin (TCP 443) |
| **`h_cdn_a`** | Alternate 4K CDN Mirror | `10.30.0.21/8` | `s7` (`GW-SUB`) | Replica media/backup server (TCP 8080) |
| **`h_decoy`** | Innocent Decoy Server | `10.30.0.30/8` | `s7` (`GW-SUB`) | Indirect Crossfire LFA target (UDP 8080) |

#### Table Y: Link Capacity, Scaling (1:10), Propagation Delay & Queue Parameters

| Link Segment | Real-World PTCL FlashFiber Spec | Mininet Scaled Spec (`1:10`) | Propagation Delay | Max Queue | Bottleneck Role |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Residential 1G ONT $\leftrightarrow$ OLT | 1.0 Gbps | 100 Mbps | 2 ms | 120 pkts | High-speed fiber access |
| Residential 250M ONT $\leftrightarrow$ OLT | 250 Mbps | 50 Mbps | 3 ms | 80 pkts | Standard fiber access |
| **GPON OLT (`s1/s2`) $\leftrightarrow$ BNG (`s3/s4`)** | **1.244 Gbps (Shared Up)** | **125 Mbps** | **2 ms** | **100 pkts** | **Bottleneck #1 (GPON Split)** |
| Metro BNG (`s3/s4`) $\leftrightarrow$ PIE (`s5/s6`) | 25 Gbps | 250 Mbps | 3 ms | 200 pkts | Metro aggregation |
| Inter-City PIE (`s5`) $\leftrightarrow$ PIE (`s6`) | 30 Gbps | 300 Mbps | 14 ms | 300 pkts | Karachi–Lahore optical trunk |
| **Primary Submarine (`s5`) $\leftrightarrow$ `s7`** | **20 Gbps** | **200 Mbps** | **4 ms** | **120 pkts** | **Bottleneck #2 (Crossfire Target)** |
| **Backup Submarine (`s6`) $\leftrightarrow$ `s7`** | **20 Gbps** | **200 Mbps** | **16 ms** | **200 pkts** | **CFR-RL Elephant Reroute Path** |
| Gateway (`s7`) $\leftrightarrow$ Core Servers | 50 Gbps | 500 Mbps | 1 ms | 1000 pkts | Data center server fabric |

**Flat Layer-2 Addressing & Loop Prevention:** All 12 hosts are configured on a shared `/8` subnet (`10.x.x.x/8`) with `autoStaticArp=True`, enabling direct Layer-2 OpenFlow switching without requiring an external Layer-3 gateway. Because `s5`, `s6`, and `s7` form a redundant optical triangle required for CFR-RL multipath rerouting, Spanning Tree Protocol (`stp_enable=true`) is enabled on `s5–s7` to prevent Layer-2 broadcast storms during standalone forwarding.

---

### ADD 3: Implementation Architecture, Provenance & OpenFlow 1.3 Rules *(Insert in Section 4)*

#### 4.3 Academic Provenance & Pure-Python Implementation Disclosure
Both replicated academic mechanisms (`controller/papers/paper1_xai_sdn.py` and `controller/papers/paper2_cfr_rl.py`) were **implemented from scratch in pure Python** (zero heavy external ML/TensorFlow dependencies) directly from the mathematical formulations and algorithms published in Ahmad et al. (2026) and Zhang et al. (2020), rather than copied from external repositories. They are orchestrated sequentially inside `PTCLFlashFiberOrchestrator` (`controller/ptcl_flashfiber_orchestrator.py`):

1. **Stage 1 — Telemetry Ingestion:** Collects 1-second sliding-window flow records (`FlowSample`) and trunk utilization vectors from `sFlow-RT` (port `8008` REST / `6343` UDP).
2. **Stage 2 — Paper 1 Security Arbitration (`XAISDNDetector`):** Updates the $\mathcal{O}(1)$ 8-metric `RollingEntropyTracker`, classifies each flow via the 15-tree `ExplainableRandomForest`, and computes root-to-leaf probability-shift attributions. High-confidence attacks ($P \ge 0.75$ or `GPON_UPSTREAM_FLOOD`) trigger an OpenFlow Table 1 `DROP` rule; moderate-confidence anomalies ($0.60 \le P < 0.75$) trigger a `METER` throttle.
3. **Stage 3 — Post-Security Load Adjustment:** Subtracts dropped/throttled malicious bandwidth from the live traffic matrix *before* invoking traffic engineering, preventing Paper 2 from wasting backup capacity on attack traffic.
4. **Stage 4 — Paper 2 Traffic Engineering (`CFRRLTrafficEngineer`):** If residual primary trunk MLU exceeds $0.70$, the online REINFORCE policy scores active flows using features $[\text{bitrate\_norm}, \text{congestion\_exposure}, \text{is\_elephant}, \text{mice\_guard}]$. A strong negative `mice_guard` weight ($-3.50$) guarantees gaming and VoIP mice flows remain on the $4\text{ ms}$ primary path while at most $K \le 0.25|F|$ critical elephants are steered via OpenFlow Table 2 onto `s5 -> s6 -> s7`.
5. **Stage 5 — Northbound Enforcement:** Pushes JSON flow-mods to OpenDaylight RESTCONF (`PUT /restconf/config/opendaylight-inventory:nodes/node/{id}/table/{t}/flow/{fid}`), with automatic direct `ovs-ofctl -O OpenFlow13 add-flow` fallback for uninterrupted execution.

#### Table Z: OpenFlow 1.3 Multi-Table Flow-Mod Specification

| Table | Priority | Triggering Module | Match Fields | OpenFlow Action | Hard / Idle Timeout |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **0** | 600 | Packet Hygiene | Oversized ICMP / spoofed bogons | `DROP` (clean $\rightarrow$ `goto_table:1`) | Permanent |
| **1** | 500 | **Paper 1 (XAI-SDN)** | `udp, nw_src=10.10.0.91, tp_dst=27015` (at `s1`) | `DROP` (Surgical GPON Quarantine) | 60 s / 30 s |
| **1** | 500 | **Paper 1 (XAI-SDN)** | `udp, nw_src=10.10.0.91, nw_dst=10.20.0.10` (at `s3`) | `DROP` (East-West Ingress Shield) | 60 s / 30 s |
| **1** | 450 | **Paper 1 (XAI-SDN)** | Borderline Crossfire burst ($0.60 \le P < 0.75$) | `meter:1, goto_table:2` | 60 s / 30 s |
| **2** | 300 | **Paper 2 (CFR-RL)** | `tcp, nw_src=10.10.0.11, tp_dst=443` (at `s5`) | `output:2` (Steer to `s6` Backup Trunk) | 60 s / 30 s |
| **3** | 100 | Default ECMP / QoS | All remaining / mice flows (`h_gamer_k`, `h_voip_l`) | `NORMAL` / shortest $4\text{ ms}$ primary path | Permanent |

---

### ADD 4: Real-Time Telemetry, Idle Baseline & Live Verification *(Insert as Section 5.5 or in Section 6)*

#### Live Telemetry Architecture & Idle Baseline Analysis
Every OpenFlow switch (`s1–s7`) exports RFC 3176 sFlow v5 UDP datagrams (1-in-64 sampling, 1-second counter polling) to `sFlow-RT` (`6343/udp`), and the 19-node, 19-link topology is registered via `PUT /topology/json` so `mininet-dashboard`, `browse-flows`, and `browse-metrics` display live switch/host utilization.

Notably, during "idle" operation (when no attack is active), `sFlow-RT` observes steady baseline traffic exceeding $140\text{ KB}$ within the first 10 seconds. This reflects two realistic ISP phenomena:
1. **Active Residential Baseline (~24% Link Utilization):** Normal FlashFiber operation continuously carries legitimate gaming (`h_gamer_k`), 4K streaming (`h_4k_k`), cloud backup (`h_cloud_k`), and VoIP (`h_voip_l`) traffic so attack surges stand out clearly above normal load.
2. **Telemetry & Control-Plane Overhead (~14 KB/s):** Exporting per-interface counter and flow datagrams across 7 switches (~2 KB/switch/s) plus Spanning Tree Protocol (STP) BPDU frames every 2 seconds on the `s5–s6–s7` ring contributes steady background telemetry. Crucially, the SDN orchestrator remains completely passive during this healthy baseline and intervenes *only* when entropy collapses (`XAI-SDN`) or link utilization exceeds 70% (`CFR-RL`).

#### Methodological Scope: Emulation vs. Deterministic Simulation
To ensure both live realism and reproducible quantitative benchmarking, our platform separates two execution layers that share the **exact same** `XAISDNDetector` and `CFRRLTrafficEngineer` classes:
- **Real Data-Plane Emulation (`ptcl_vm2_mininet` & Two-VM Lab):** Executes genuine Linux network namespaces, virtual Ethernet links with HTB shaping (`1:10` bandwidth scale), Open vSwitch OpenFlow 1.3 switches (`s1–s7`), live `mininet>` PTY CLI (`scripts/mininet_cli_daemon.py`), and the official `sflow/sflow-rt` collector.
- **Deterministic Ablation Harness (`evaluation/flashfiber_simulator.py`):** Evaluates all four configurations across identical random seeds over 60 seconds using an M/M/1 + tail-drop bufferbloat queuing model, ensuring sub-second reproducibility for academic reporting and live class demonstrations.

#### Live Verification & Screenshot Checklist *(Insert your actual screenshots here in LaTeX!)*
Include these **4 high-impact screenshots** as Figures in your report:
1. **Figure A (Task 1 — Mininet CLI & Connectivity Proof):** Screenshot from Tab 1's live Mininet PTY CLI showing `nodes`, `net`, and `h_gamer_k ping -c 4 10.30.0.10` succeeding with 0% packet loss and ~12–16 ms RTT.
2. **Figure B (Task 1 — Controller / sFlow-RT 19-Node Topology Discovery):** Screenshot of `https://dcnp.basilsaeedbari.com/sflow/app/mininet-dashboard/html/index.html#topology` showing all 7 switches (`s1–s7`) and 12 hosts (`h_gamer_k`..`h_decoy`) discovered live.
3. **Figure C (Task 2 — Unprotected vs. Protected Live Command Center):** Side-by-side screenshots of `https://dcnp.basilsaeedbari.com` during Act 4 Crossfire LFA (glowing red links & latency spike) vs. Protected Mode (emerald green links, backup Lahore optical trunk active, RTT recovered).
4. **Figure D (Task 2 — sFlow-RT Top Ports & Annotated Browse-Metrics):** Screenshot of `mininet-dashboard#charts` (smooth Top Ports curve) and `browse-metrics` showing annotated switch agent IDs (`10.0.0.1 (s1: KHI-OLT)` through `10.0.0.7 (s7: GW-SUB)`).

---

### ADD 5: Interactive NOC Command Center & Dual Deployment *(Expand Section 6)*

Update the second bullet of Section 6 to reflect the final architecture accurately:
- **Dual-Mode Deployment (Portainer Docker Compose + Manual Two-VM Lab):**
  - **Containerized Stack (`docker-compose.yml`):** Orchestrates four isolated services on internal `sdn-lab-net` behind a Caddy HTTPS reverse proxy (`proxy-net`) serving `https://dcnp.basilsaeedbari.com`:
    1. `ptcl_noc_portal`: Python 3 standard-library HTTP server (`web/noc_dashboard.py`, zero external web framework dependencies) providing an all-in-one Live Command Center (animated load-reactive topology SVG, 1-click Unprotected & Protected 4-act sequencers, live 1-second RTT/load charts, embedded interactive Mininet PTY terminal, and a `/sflow/*` reverse proxy with human-readable IP-to-hostname annotations and 5 pre-configured `browse-flows` presets).
    2. `ptcl_vm1_controller`: Runs `PTCLFlashFiberOrchestrator` (`XAI-SDN` + `CFR-RL`) with a live health API on port `8182`.
    3. `ptcl_vm1_sflow_rt`: Official `sflow/sflow-rt` collector pre-installed with `browse-flows`, `browse-metrics`, and `mininet-dashboard`.
    4. `ptcl_vm2_mininet`: Privileged Ubuntu container running Open vSwitch, `ptcl_flashfiber_topo.py` inside a live Linux PTY (`mininet_cli_daemon.py`), and RFC 3176 sFlow v5 telemetry export (`sflow_live_streamer.py`).
    5. `ptcl_vm1_opendaylight` *(optional `--profile odl`)*: Full OpenDaylight Karaf controller for RESTCONF flow-mod testing.
  - **Manual Two-VM Ubuntu Lab:** Fully preserved via `scripts/setup_vm1_controller.sh` (OpenDaylight + sFlow-RT) and `scripts/setup_vm2_mininet.sh` (Mininet + OVS), alongside a companion Cisco Packet Tracer topology reference (`topology/dcnproject.pkt`).

---

### ADD 6: Formal References *(Insert as Section 8 after Conclusion & Future Work)*

#### References
1. A. Ahmad, A. Akarma, A. Ali, H. Muneer, and T. A. Syed, *"XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Real-Time DDoS Detection in Software Defined Networks,"* arXiv preprint arXiv:2609.05701, 2026. Available: https://arxiv.org/abs/2609.05701
2. J. Zhang, M. Ye, Z. Guo, C.-Y. Yen, and H. J. Chao, *"CFR-RL: Traffic Engineering with Reinforcement Learning in SDN,"* IEEE Journal on Selected Areas in Communications (JSAC), vol. 38, no. 10, pp. 2249–2259, Oct. 2020 (arXiv:2004.11986). Available: https://arxiv.org/abs/2004.11986
3. B. Lantz, B. Heller, and N. McKeown, *"A Network in a Laptop: Rapid Prototyping for Software-Defined Networks,"* Proc. 9th ACM SIGCOMM Workshop on Hot Topics in Networks (HotNets-IX), 2010. (Mininet: https://mininet.org/)
4. Open Networking Foundation (ONF), *"OpenFlow Switch Specification, Version 1.3.5,"* ONF TS-025, Mar. 2015.
5. Linux Foundation, *"OpenDaylight SDN Controller Platform Documentation,"* 2026. Available: https://docs.opendaylight.org/
6. P. Phaal and M. Lavine, *"sFlow Version 5,"* sFlow.org / RFC 3176 Specification, and InMon Corp., *"sFlow-RT Real-Time Analytics Engine,"* 2026. Available: https://sflow-rt.com/
7. M. S. Kang, S. B. Lee, and V. D. Gligor, *"The Crossfire Attack,"* Proc. IEEE Symposium on Security and Privacy (SP), pp. 127–141, 2013.
