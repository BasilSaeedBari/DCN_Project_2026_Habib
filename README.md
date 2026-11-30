# PTCL FlashFiber (2026) SDN-Enabled Network Architecture
### Data Communication & Networking (DCN) — Course Project (Fall 2026) · Habib University

[![SDN Pipeline](https://img.shields.io/badge/Pipeline-Mininet%20%E2%86%92%20OVS%20%E2%86%92%20ODL%20%E2%86%92%20sFlow--RT%20%E2%86%92%20XAI--SDN%20%2B%20CFR--RL-0f172a)]()
[![Literature Review](https://img.shields.io/badge/Papers%20Analyzed-61%20(2020--2026)-10b981)](reports.md)
[![Knowledge Graph](https://img.shields.io/badge/Graphify-286%20Nodes%20%C2%B7%20595%20Edges-3b82f6)](graphify-out/graph.html)

---

## 1. Project Scope & 2026 Modernization (ADSL 2010 → PTCL FlashFiber 2026)

### Why We Re-Architected
Our initial prototype reconstructed PTCL's legacy **2010 2 Mbps ADSL PIE backbone**. Following instructor feedback that restricting the problem to 2 Mbps ADSL is outdated in an era of gigabit residential fiber, we re-architected the entire system around **PTCL FlashFiber (2026 FTTH / GPON / XGS-PON)** (50 Mbps, 100 Mbps, 250 Mbps, and 1 Gbps subscriber plans).

### Why Network Failures Still Happen on Modern PTCL FlashFiber
Faster access links do **not** eliminate congestion or DDoS—they **shift and amplify** failure points:

| Failure / Attack Point on Modern FlashFiber | Physical & Architectural Root Cause (2026) | Impact Without SDN |
| :--- | :--- | :--- |
| **1. Shared GPON Upstream Bottleneck** | GPON OLT PON ports share **1.244 Gbps upstream** across 32–64 residential ONTs (1:32 / 1:64 optical split). A single compromised 250 Mbps–1 Gbps ONT flooding upstream saturates the entire splitter. | Neighboring gamers, VoIP, and telehealth users suffer severe jitter (>400 ms) and >50% packet loss. |
| **2. Amplified Crossfire / Carpet-Bombing LFA** | Compromised 100–250 Mbps fiber ONTs have 50×–100× the botnet amplification of 2010 ADSL modems, easily saturating **PIE inter-city optical trunks** or **Submarine Cable Gateways (SEA-ME-WE / PEACE / TW1)** via decoy flows. | Nationwide degradation of international gaming and cloud apps while target servers see no direct attack. |
| **3. BNG & Peering Microbursts / Bufferbloat** | 1 Gbps fiber elephant flows (4K/8K streaming, cloud backups, game patches) converging onto shared Metro BNG and peering queues cause deep tail-latency spikes. | Interactive mice flows lose SLA (<35 ms) despite high average link capacity. |
| **4. East-West Lateral & Compromised CPE Threats** | Lack of zero-trust micro-segmentation at the OLT/BNG edge lets compromised residential routers flood peer subscribers or trigger control-plane packet-in storms. | Targeted subscriber choking and controller saturation. |

---

## 2. Modern PTCL FlashFiber (2026) Network Topology & 6-Stage SDN Pipeline

![PTCL FlashFiber 2026 SDN Topology](docs/images/ptcl_flashfiber_topology.svg)

<details>
<summary><b>ASCII Topology View (Terminal-Friendly Reference)</b></summary>

```text
                    [ EXTERNAL SDN CONTROL PLANE (VM 1 / Docker Stack) ]
         [ OpenDaylight :6653/:8181 ]   [ sFlow-RT :6343/:8008 ]   [ XAI-SDN + CFR-RL ]
                                             |
                      OpenFlow 1.3 Flow-Mods | sFlow v5 Telemetry
                                             v
  Karachi ONTs (10.10.0.0/24)                                         Submarine & CDN (10.30.0.0/24)
  [h_gamer_k, h_4k_k, h_cloud_k] --+                                  +--> [h_game_s :27015]
  [h_bot_k1 (1G), h_bot_k2] -------+-> [s1: KHI-OLT] ==(1.244G Up)==> [s3: KHI-BNG] --> [s5: PIE-KHI] ==(Primary 20G, 4ms)==> [s7: GW-SUB] --> [h_cdn_p / h_cdn_a]
                                        (XAI-SDN Edge)                 (Tables 0-3)      (CFR-RL Pivot)    (Crossfire Target)       ^          +--> [h_decoy (LFA)]
                                                                                              | (30G, 14ms)                         |
  Lahore ONTs (10.20.0.0/24)                                                                  v                                     |
  [h_voip_l, h_4k_l, h_bot_l1] ------> [s2: LHR-OLT] ==(1.244G Up)==> [s4: LHR-BNG] --> [s6: PIE-LHR] ==(CFR-RL Alt 20G, 16ms)======+
```

</details>

Every component of the system implements the required closed-loop SDN architecture:

```
Mininet Topology (ptcl_flashfiber_topo.py)
   ──► OpenFlow 1.3 Switches (OVS s1..s7, Multi-Table Pipeline Tables 0–3)
         ──► External SDN Controller (OpenDaylight RESTCONF + OVS Fallback)
               ──► SDN Application / Monitoring Logic (sFlow-RT + Paper 1 XAI-SDN + Paper 2 CFR-RL)
                     ──► Network Control Action (Surgical DROP / METER / Critical-Flow REROUTE)
                           ──► Performance Evaluation (Latency, p95, Packet Loss, MLU, Goodput, F1, TCAM)
```

---

## 3. Literature Review & Knowledge Graph (61 Papers, 2020–2026)

We acquired, downloaded, parsed, and synthesized **61 open-access SDN/DCN research papers (2020–2026)** across **9 domains** (DDoS Detection & Protection, Traffic Engineering, QoS Management, Load Balancing, Network Monitoring & Telemetry, Anomaly Detection, Bandwidth Management, Access Control & Security, and Intent-Based Networking).

- **Full Literature Report & 61-Paper Catalog:** [`reports.md`](reports.md)
- **Reproducible Acquisition & Analysis Pipeline:** [`scripts/fetch_papers.py`](scripts/fetch_papers.py) · [`scripts/analyze_papers.py`](scripts/analyze_papers.py) · [`research/papers_metadata.json`](research/papers_metadata.json)
- **Interactive Knowledge Graph (`graphify`):** [`graphify-out/graph.html`](graphify-out/graph.html) · [`graphify-out/GRAPH_REPORT.md`](graphify-out/GRAPH_REPORT.md) (**286 nodes · 595 edges · 14 communities** connecting all 61 papers, 9 SDN domains, controllers, techniques, `reports.md`, and every source module).

### Cross-Cutting Findings from the 61 Papers
1. **Static rate thresholds fail on modern high-speed SDN:** 2024–2026 security papers converge on **lightweight rolling entropy + ML with Explainable AI (XAI)** so NOC operators get human-readable justification for automated drops.
2. **Global rerouting breaks high-speed networks:** Rerouting all flows during congestion exhausts switch TCAM tables and causes TCP reordering; **RL-guided selective rerouting of critical elephant flows (10%–21.3% of traffic)** achieves near-optimal Maximum Link Utilization (MLU).
3. **Sampled telemetry (sFlow-RT / INT) + OpenFlow 1.3 multi-table pipelines** provide sub-second visibility without overwhelming the OpenDaylight control plane.

---

## 4. Two Replicated Academic Paper Implementations

From our 61-paper review, we selected and replicated **two complementary papers** directly inside [`controller/ptcl_flashfiber_orchestrator.py`](controller/ptcl_flashfiber_orchestrator.py):

### Paper 1: XAI-SDN (2026) — Explainable Entropy-Guided Real-Time DDoS Detection
- **Source:** Adeel Ahmad, Ali Akarma, Ahmad Ali, Hammad Muneer, Toqeer Ali Syed, *"XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Real-Time DDoS Detection in Software Defined Networks"*, `arXiv:2609.05701v1` (2026). [arXiv Link](https://arxiv.org/abs/2609.05701v1) · Local PDF: `research/papers/02_2026_2609.05701.pdf`.
- **Implementation:** [`controller/papers/paper1_xai_sdn.py`](controller/papers/paper1_xai_sdn.py)
- **How It Works & Helps FlashFiber:**
  - Computes **8 $\mathcal{O}(1)$ rolling Shannon entropy metrics** (`src_ip`, `dst_ip`, `src_port`, `dst_port`, `protocol`, `pkt_size`, `iat_bucket`, `flow_flags`) over sliding flow windows.
  - Feeds entropy + flow features into a lightweight **Random Forest classifier** with **SHAP-style tree-path feature attributions**.
  - Pushes surgical **OpenFlow Table 1 `DROP`/`METER`** rules at the ingress GPON OLT (`s1`, `s2`) and Metro BNG (`s3`, `s4`), stopping compromised 1G ONT floods and Crossfire bots with **0 false positives** and full NOC audit logs.

### Paper 2: CFR-RL (2020) — Critical Flow Rerouting with Reinforcement Learning
- **Source:** Junjie Zhang, Minghao Ye, Zehua Guo, Chen-Yu Yen, H. Jonathan Chao, *"CFR-RL: Traffic Engineering with Reinforcement Learning in SDN"*, `arXiv:2004.11986v1` (2020) / IEEE JSAC. [arXiv Link](https://arxiv.org/abs/2004.11986v1) · Local PDF: `research/papers/08_2020_2004.11986.pdf`.
- **Implementation:** [`controller/papers/paper2_cfr_rl.py`](controller/papers/paper2_cfr_rl.py)
- **How It Works & Helps FlashFiber:**
  - Uses an **online REINFORCE policy-gradient selector** to pick only the **top-$K$ critical elephant flows** ($\le 25\%$ of flows) when link utilization exceeds 70%.
  - Computes **Min-Max Link Utilization (MLU)** alternate paths across PTCL's PIE optical core (`PIE-KHI → PIE-LHR → GW-SUB`), pushing **OpenFlow Table 2 `REROUTE`** rules while keeping latency-sensitive gaming/VoIP mice flows on the shortest primary optical path.

---

## 5. Before vs. After Simulation Findings (PTCL FlashFiber 2026)

Evaluated via [`evaluation/flashfiber_simulator.py`](evaluation/flashfiber_simulator.py) over a 60-second, 4-act FlashFiber stress scenario (Normal Peak → Compromised 1G ONT GPON Flood → Multi-ONT Crossfire LFA + 4K/8K Microburst → Compound Simultaneous Stress). Full report: [`evaluation/EVALUATION_REPORT.md`](evaluation/EVALUATION_REPORT.md).

| Configuration | Mean Gaming RTT | p95 Gaming RTT | Packet Loss | Peak MLU | Benign Goodput | XAI-SDN F1 | Avg TCAM Rules |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Unprotected FlashFiber (Baseline)** | 444.88 ms | 620.82 ms | 51.57% | 2.20 | 48.4% | 0.0000 | 0.00 |
| **2. Paper 1 Only (XAI-SDN)** | 63.88 ms | 105.14 ms | 0.39% | 0.93 | 99.6% | 1.0000 | 2.00 |
| **3. Paper 2 Only (CFR-RL)** | 302.44 ms | 525.21 ms | 40.82% | 2.20 | 59.2% | 0.0000 | 1.91 |
| **4. Combined XAI-SDN + CFR-RL** | **55.94 ms** (-87.4%) | **92.06 ms** (-85.2%) | **0.39%** (-99.2%) | **0.93** (-57.7%) | **99.6%** | **1.0000** | **2.42** |

![Gaming Latency Before vs After](evaluation/charts/latency_comparison.svg)

![Maximum Link Utilization Before vs After](evaluation/charts/mlu_comparison.svg)

---

## 6. Software Engineering & Project Management (SE / PM)

### SE Documentation & Formal Notations
- **Zero-to-Hero Beginner & Presenter Guide (Real-Life Metaphors + Viva Q&A):** [`docs/COMPLETE_BEGINNER_GUIDE.md`](docs/COMPLETE_BEGINNER_GUIDE.md) — Read this cover-to-cover to understand every concept from scratch.
- **Executive Presentation Deck (12 Slides, Updated for FlashFiber 2026):** [`PTCL_2010_SDN_Architecture_Presentation.pptx`](PTCL_2010_SDN_Architecture_Presentation.pptx) (reproducible via [`scripts/generate_presentation.py`](scripts/generate_presentation.py)).
- **Software Requirements Specification (IEEE 830 / ISO 29148):** [`docs/SRS.md`](docs/SRS.md) — Functional (`FR-01`–`FR-07`) & Non-Functional (`NFR-01`–`NFR-05`) requirements mapped to the 6-stage pipeline.
- **UML 2.5 System Architecture:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Mermaid **Component**, **Deployment**, **Class**, **Sequence**, and **OpenFlow 1.3 Multi-Table State Machine** diagrams.
- **Architecture Decision Records:** [`docs/ADRs.md`](docs/ADRs.md) — `ADR-001` (FlashFiber Pivot), `ADR-002` (XAI-SDN Replication), `ADR-003` (CFR-RL Replication), `ADR-004` (Dual-Mode Linux VM + Local Harness Verification).
- **Companion Packet Tracer Reference:** [`topology/dcnproject.pkt`](topology/dcnproject.pkt).

### Phased Execution Plan & Handoff Continuity
Tracked in [`HANDOFF.md`](HANDOFF.md) so any team member or agent can inspect state, commit history, and resume seamlessly:

| Phase | Scope | Status | Git Commit |
| :---: | :--- | :---: | :---: |
| **Phase 1** | Handoff tracker, Packet Tracer ref, acquire 61 papers (2020–2026) | `DONE` | `9bdfb69` |
| **Phase 2** | Analyze 61 PDFs, generate `reports.md`, connect in `graphify` | `DONE` | `17c3d3d` |
| **Phase 3** | Modern PTCL FlashFiber re-architecture & SE docs (SRS, UML, ADRs) | `DONE` | `61e383f` |
| **Phase 4** | FlashFiber Mininet OpenFlow 1.3 topology & modern traffic/attack profiles | `DONE` | `f469b18` |
| **Phase 5** | Replicate XAI-SDN & CFR-RL, run before/after evaluation, rebuild `graphify` | `DONE` | `c74164f` |

### Repository Structure
```text
├── README.md                              # Project overview, findings, SE/PM & quick start
├── HANDOFF.md                             # Multi-phase PM & agent continuity tracker
├── reports.md                             # 61-paper SDN literature review (2020-2026)
├── docs/
│   ├── SRS.md                             # Functional & non-functional requirements
│   ├── ARCHITECTURE.md                    # UML Component, Deployment, Class, Sequence, State diagrams
│   └── ADRs.md                            # Architecture Decision Records (ADR-001..004)
├── topology/
│   ├── ptcl_flashfiber_topo.py            # Modern 2026 PTCL FlashFiber Mininet topology (s1..s7)
│   ├── ptcl_pie_topo.py                   # Legacy 2010 PTCL PIE baseline topology
│   └── dcnproject.pkt                     # Companion Cisco Packet Tracer topology reference
├── controller/
│   ├── ptcl_flashfiber_orchestrator.py    # Unified FlashFiber SDN Orchestrator (ODL + OVS + sFlow)
│   ├── ptcl_sdn_orchestrator.py           # Legacy 2010 SDN orchestrator
│   └── papers/
│       ├── paper1_xai_sdn.py              # Replicated Paper 1: XAI-SDN (arXiv:2609.05701)
│       └── paper2_cfr_rl.py               # Replicated Paper 2: CFR-RL (arXiv:2004.11986)
├── traffic/
│   ├── flashfiber_traffic.py              # Modern fiber gaming, 4K, GPON flood & Crossfire profiles
│   └── traffic_generator.py               # Legacy 2010 traffic profiles
├── evaluation/
│   ├── flashfiber_simulator.py            # Reproducible closed-loop Before vs. After harness
│   ├── EVALUATION_REPORT.md               # Quantitative comparison & XAI-SDN attribution logs
│   ├── results/                           # JSON & CSV benchmark datasets
│   └── charts/                            # SVG latency & MLU comparison plots
├── scripts/
│   ├── fetch_papers.py                    # Reproducible 61-paper arXiv downloader (2020-2026)
│   ├── analyze_papers.py                  # Automated PDF signal & metric extractor
│   ├── generate_reports_and_graph.py      # reports.md + graphify knowledge graph builder
│   ├── setup_vm1_controller.sh            # VM 1 setup (OpenDaylight + sFlow-RT)
│   ├── setup_vm2_mininet.sh               # VM 2 setup (Mininet + OVS)
│   └── run_demo.sh                        # Live presentation demo launcher
├── web/
│   └── noc_dashboard.py                   # Isolated NOC Web Controller & Attack Simulator (:5000)
└── graphify-out/                          # Persistent graphify knowledge graph (HTML, JSON, Report)
```

---

## 7. Quick Start & Deployment Guide (Portainer / Docker Compose + Manual 2-VM)

### Option A: One-Click Portainer / Docker Compose Deployment (`https://dcnp.basilsaeedbari.com`)
Deploy the entire multi-container SDN stack (VM 1 Control/Telemetry + VM 2 Mininet/OVS Data Plane + Unified NOC Web Portal) directly on **Portainer** behind your Caddy reverse proxy (`proxy-net`):

1. In **Portainer → Stacks → Add Stack → Repository**:
   - **Repository URL:** `https://github.com/BasilSaeedBari/DCN_Project_2026_Habib`
   - **Reference:** `refs/heads/main`
   - **Compose path:** `docker-compose.yml`
   - Click **Deploy the stack**.
2. Caddy Docker Proxy automatically routes **`https://dcnp.basilsaeedbari.com`** to `ptcl_noc_portal:5000` via the external `proxy-net` network.

#### What Runs in the Stack
| Container | Equivalent Role | Description |
| :--- | :--- | :--- |
| **`ptcl_noc_portal`** | Unified Web Portal (`https://dcnp.basilsaeedbari.com`) | Interactive Topology View, Live Before-vs-After Simulator (XAI-SDN + CFR-RL), SHAP Attribution Logs, Mininet Act Controls, `/graph` (Graphify Explorer), `/reports` (61-Paper Report) |
| **`ptcl_vm1_controller`** | VM 1 SDN Orchestrator | Runs `PTCLFlashFiberOrchestrator` (XAI-SDN + CFR-RL) + health API on `:8182` |
| **`ptcl_vm1_sflow_rt`** | VM 1 Telemetry Engine | Official `sflow/sflow-rt` collector (`6343/udp`, REST `:8008`) |
| **`ptcl_vm2_mininet`** | VM 2 Mininet + OVS Data Plane | Privileged Ubuntu + Mininet + Open vSwitch container ready for live CLI topologies |
| **`ptcl_vm1_opendaylight`** *(optional)* | Full OpenDaylight Karaf Controller | Enable when needed via `docker compose --profile odl up -d` |

To attach directly to the live Mininet CLI inside the deployed Docker stack:
```bash
docker exec -it ptcl_vm2_mininet python3 topology/ptcl_flashfiber_topo.py --controller-ip sdn-controller --sflow-ip sflow-rt
```

### Option B: Run Local Evaluation & Research Pipeline (Windows / macOS / Linux)
```bash
# 1. Re-run the Before vs. After PTCL FlashFiber evaluation (XAI-SDN + CFR-RL)
python evaluation/flashfiber_simulator.py

# 2. (Optional) Re-download all 61 open-access 2020-2026 PDFs & rebuild reports.md + graphify
python scripts/fetch_papers.py
python scripts/analyze_papers.py
python scripts/generate_reports_and_graph.py
```

### Option C: Manual Two-VM Linux Lab Deployment (100% Preserved & Compatible)
All manual 2-VM scripts remain untouched and fully functional:
- **VM 1 (Control & Telemetry):** Run `./scripts/setup_vm1_controller.sh`, start `sFlow-RT` (`./start.sh`) and `OpenDaylight` (`./karaf`, install `odl-restconf`, `odl-l2switch-switch`, `odl-openflowplugin-flow-services-rest`), then launch:
  ```bash
  python3 controller/ptcl_flashfiber_orchestrator.py --odl-ip <VM1_IP> --sflow-ip <VM1_IP>
  ```
- **VM 2 (Mininet Data Plane & NOC UI):** Run `./scripts/setup_vm2_mininet.sh`, then launch:
  ```bash
  sudo python3 topology/ptcl_flashfiber_topo.py --controller-ip <VM1_IP> --sflow-ip <VM1_IP>
  python3 web/noc_dashboard.py   # Access NOC UI at http://<VM2_IP>:5000
  ```
