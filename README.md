# PTCL FlashFiber (2026) SDN-Enabled Network Architecture
### Data Communication & Networking (DCN) — Course Project (Fall 2026)
**Habib University**

> **2026 Modernization:** Re-architected from legacy PTCL 2010 ADSL to **PTCL FlashFiber (FTTH / GPON / XGS-PON)**, grounded in a **61-paper SDN literature review (2020–2026)** and **2 replicated academic paper implementations**:
> - **Literature Review (61 Papers, 2020–2026):** [`reports.md`](reports.md) · [`scripts/fetch_papers.py`](scripts/fetch_papers.py)
> - **Software Engineering Documentation:** [`docs/SRS.md`](docs/SRS.md) · [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) (UML Component/Deployment/Class/Sequence/State diagrams) · [`docs/ADRs.md`](docs/ADRs.md) · [`HANDOFF.md`](HANDOFF.md)
> - **Modern PTCL FlashFiber Topology & Orchestrator:** [`topology/ptcl_flashfiber_topo.py`](topology/ptcl_flashfiber_topo.py) · [`topology/dcnproject.pkt`](topology/dcnproject.pkt) · [`controller/ptcl_flashfiber_orchestrator.py`](controller/ptcl_flashfiber_orchestrator.py)
> - **Replicated Academic Papers:**
>   1. **XAI-SDN (Ahmad et al., 2026, arXiv:2609.05701):** [`controller/papers/paper1_xai_sdn.py`](controller/papers/paper1_xai_sdn.py) — O(1) rolling 8-metric Shannon entropy + Random Forest + explainable feature attribution.
>   2. **CFR-RL (Zhang et al., 2020, arXiv:2004.11986):** [`controller/papers/paper2_cfr_rl.py`](controller/papers/paper2_cfr_rl.py) — RL critical elephant-flow selection + Min-Max Link Utilization (MLU) rerouting.
> - **Before vs. After Quantitative Evaluation:** [`evaluation/EVALUATION_REPORT.md`](evaluation/EVALUATION_REPORT.md) (**87.4%** latency reduction, **99.2%** packet loss reduction, **99.6%** benign goodput, **2.42** avg TCAM rules)
> - **Interactive Knowledge Graph (`graphify`):** [`graphify-out/graph.html`](graphify-out/graph.html) · [`graphify-out/GRAPH_REPORT.md`](graphify-out/GRAPH_REPORT.md)

---

## Historical Baseline: Legacy PTCL 2010 PIE Architecture

## 📌 Executive Summary & Motivation
In ~2010, Pakistan's broadband landscape was defined by **PTCL's 2 Mbps ADSL Student Packages**, the internal **PTCL Buzz Media Portal**, and popular community game servers (**Counter-Strike 1.6, Team Fortress 2, and Minecraft**). Despite being beloved cultural staples, this ecosystem suffered from chronic networking failures:
1. **Rage DoSing:** Frustrated players could flood game servers on UDP port `27015`, taking the entire community offline.
2. **Targeted Subscriber Choking:** Players in P2P game lobbies or voice chats easily leaked public dynamic IPs. Flooding an opponent's 2 Mbps ADSL line caused severe bufferbloat on old DSLAM modems, dropping their connection.
3. **PTCL Buzz Backbone Congestion:** Unmanaged elephant video streaming flows saturated the single core OSPF shortest path, destroying game ping for everyone.
4. **Indirect DDoS Attacks (Link-Flooding / Crossfire Attack):** Attackers flooded decoy endpoints to saturate shared backbone transit links, leaving the target server unaware of why users were disconnecting.

### 💡 The Modern Solution
This project reconstructs the authentic **PTCL PIE (Pakistan Internet Exchange) Backbone Expansion** using **Mininet**, an external **OpenFlow 1.3 Controller (OpenDaylight)**, and an **sFlow-RT Telemetry Engine**. We replace legacy static routing with an **Intelligent SDN Orchestrator** featuring:
- **Multi-Table OpenFlow 1.3 Pipeline (Tables 0–3)** with Ingress Packet Inspection (ICMP Ping-of-Death rejection).
- **Edge Micro-Quarantine:** Isolates abusive game floods at the ingress PE switch without disconnecting the subscriber's web browsing.
- **Dynamic Subscriber Ingress Shield:** Blocks malicious inter-residential ADSL saturation attacks.
- **Link Flooding Attack (LFA / Crossfire) Defense:** Detects core transit link saturation and dynamically reroutes elephant web traffic over secondary paths.
- **Virtual IP (VIP) Anycast Load Balancing:** Distributes media requests dynamically between primary and replica streaming servers.

---

## 🏛️ Authentic Network Architecture (PTCL PIE Model)

```
                            [ OpenDaylight (ODL) Controller + sFlow-RT Telemetry ]
                                                |  (OpenFlow 1.3 / RESTCONF)
                                                v
              +-------------------------------------------------------------------+
              |                      PTCL PIE BACKBONE MESH                       |
              |                                                                   |
  Karachi     |   [s3: Karachi PE] -------- [s1: Karachi Core (P)]                |
  Exchange A  |          |                        |             \ (Primary Transit|
  10.1.0.0/24 |          | (20 Mbps)              | (10 Mbps)    \  10 Mbps, 5ms) |
  [h_gamer1]  |          |                        |               \               |
  [h_stream1] |          v                        v                v              |
  [h_rage]    |   [s4: Lahore PE]  -------- [s2: Lahore Core (P)] -> [s5: DC PE]  |
              |                                            (Secondary Transit     |
  Lahore      |                                             10 Mbps, 30ms) |      |
  Exchange B  +------------------------------------------------------------|------+
  10.2.0.0/24                                                              v
  [h_victim]                                                +----------------------------+
  [h_bot1]                                                  | PTCL Data Center Subnet    |
  [h_bot2]                                                  | 10.3.0.0/24                |
                                                            | - h_game (CS 1.6 / TF2)    |
                                                            | - h_buzz_pri (Buzz Movie)  |
                                                            | - h_buzz_alt (Buzz Mirror) |
                                                            | - h_decoy (Crossfire Target|
                                                            | - VIP: 10.3.0.100          |
                                                            +----------------------------+
```

### Addressing & Component Table

| Node Name | Role | IP Address | MAC Address | Subnet / Switch Connection | Characteristics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`s1`** | Karachi Core P-Router (Cisco 7609) | DPID: `...01` | - | Core Backbone | OpenFlow 1.3 Switch |
| **`s2`** | Lahore Core P-Router (Cisco 7609) | DPID: `...02` | - | Core Backbone | OpenFlow 1.3 Switch |
| **`s3`** | Karachi PE Edge (Cisco 7206) | DPID: `...03` | - | Access / Ingress | OpenFlow 1.3 Switch |
| **`s4`** | Lahore PE Edge (Cisco 7206) | DPID: `...04` | - | Access / Ingress | OpenFlow 1.3 Switch |
| **`s5`** | Central Data Center PE Gateway | DPID: `...05` | - | DC Gateway | OpenFlow 1.3 Switch |
| **`h_gamer1`** | Legitimate CS 1.6 Gamer | `10.1.0.10` | `00:00:10:01:00:10` | Subnet 1 (`s3`) | 2 Mbps ADSL2+, 15ms delay |
| **`h_stream1`**| Legitimate Buzz Downloader | `10.1.0.11` | `00:00:10:01:00:11` | Subnet 1 (`s3`) | 2 Mbps ADSL2+, 15ms delay |
| **`h_rage`** | Attacker (Rage DoS / Flooder) | `10.1.0.99` | `00:00:10:01:00:99` | Subnet 1 (`s3`) | 2 Mbps ADSL2+, 15ms delay |
| **`h_victim`** | Targeted Victim Subscriber | `10.2.0.10` | `00:00:10:02:00:10` | Subnet 2 (`s4`) | 2 Mbps ADSL2+, 20ms delay |
| **`h_bot1`** | Crossfire Bot 1 | `10.2.0.98` | `00:00:10:02:00:98` | Subnet 2 (`s4`) | 2 Mbps ADSL2+, 20ms delay |
| **`h_bot2`** | Crossfire Bot 2 | `10.2.0.99` | `00:00:10:02:00:99` | Subnet 2 (`s4`) | 2 Mbps ADSL2+, 20ms delay |
| **`h_game`** | CS 1.6 / TF2 Game Server | `10.3.0.10` | `00:00:10:03:00:10` | Subnet 3 (`s5`) | UDP Port 27015 |
| **`h_buzz_pri`**| PTCL Buzz Primary Portal | `10.3.0.20` | `00:00:10:03:00:20` | Subnet 3 (`s5`) | HTTP Port 80 |
| **`h_buzz_alt`**| PTCL Buzz Replica Mirror | `10.3.0.21` | `00:00:10:03:00:21` | Subnet 3 (`s5`) | HTTP Port 80 |
| **`h_decoy`** | Decoy Target for Crossfire | `10.3.0.30` | `00:00:10:03:00:30` | Subnet 3 (`s5`) | Crossfire Link Flooding Decoy |
| **`VIP`** | Virtual IP for PTCL Buzz | `10.3.0.100` | - | Virtual / Anycast | Dynamic NAT/PAT rewrite |

---

## 🚀 Quick Start Guide

### Step 1: VM Setup
This project runs across **two Linux VMs** (or a single VM if resources are constrained):
- **VM 1 (Controller & Telemetry):** Runs OpenDaylight, sFlow-RT, and the Python Orchestrator.
- **VM 2 (Mininet Emulation):** Runs Mininet, Open vSwitch, and traffic generation scripts.

On VM 1:
```bash
chmod +x scripts/setup_vm1_controller.sh
./scripts/setup_vm1_controller.sh
```

On VM 2:
```bash
chmod +x scripts/setup_vm2_mininet.sh
./scripts/setup_vm2_mininet.sh
```

### Step 2: Start the System
1. **Start sFlow-RT (VM 1):**
   ```bash
   cd ~/sflow-rt && ./start.sh
   ```
2. **Start OpenDaylight (VM 1):**
   ```bash
   cd ~/opendaylight/bin && ./karaf
   # In Karaf console:
   feature:install odl-restconf odl-l2switch-switch odl-openflowplugin-flow-services-rest
   ```
3. **Start Mininet Topology (VM 2):**
   ```bash
   sudo python3 topology/ptcl_pie_topo.py --controller-ip <VM1_IP> --sflow-ip <VM1_IP>
   ```
4. **Start Orchestrator (VM 1 or VM 2):**
   ```bash
   python3 controller/ptcl_sdn_orchestrator.py --odl-ip <VM1_IP> --sflow-ip <VM1_IP>
   ```

### Step 3: Run Interactive Demo
Launch the test suite to execute the presentation acts:
```bash
chmod +x scripts/run_demo.sh
./scripts/run_demo.sh
```

---

## 📊 Live Demonstration Scenarios
1. **Baseline Operation:** CS 1.6 game client on `h_gamer1` achieves a steady **25 ms RTT** and **0% packet loss**.
2. **Direct Rage DoS:** Attacker `h_rage` launches a UDP 27015 burst. Gaming ping spikes to **350 ms+ (30% loss)**. Orchestrator applies an OpenFlow rule on ingress switch `s3` dropping only `h_rage`'s UDP 27015 packets. Game latency instantly recovers to 25 ms, while `h_rage` retains full HTTP browsing.
3. **Targeted Subscriber Attack:** Attacker attempts to choke `h_victim`'s ADSL modem. Controller installs an ingress shield preventing cross-residential flooding.
4. **Indirect DDoS (Crossfire Attack):** Bots flood decoy servers (`h_buzz_pri` & `h_decoy`). Game server `h_game` sees no direct attack, but transit link `s1 <-> s5` hits 100% capacity. Controller detects transit congestion via sFlow-RT and dynamically reroutes elephant web flows over `s2` (Lahore Core), restoring game traffic.
5. **Multi-Table Packet Hygiene:** Table 0 inspects ICMP payloads and drops oversized ping packets (Ping of Death / ICMP Floods) before forwarding to Table 1.

---

## 🌐 Isolated Module Plan: Interactive NOC Web Controller & Attack Simulator

### Why This Architecture?
During high-stakes course presentations, manually switching between multiple terminal tabs to copy-paste long Mininet commands creates cognitive load and introduces human error. 

To make the demonstration look commercial-grade and seamless, we created an **isolated Web-based Scenario Controller** (`web/noc_dashboard.py`). It runs directly on **VM 2 (Mininet Host)** and exposes a sleek dark-mode web console on `http://<VM2_IP>:5000`.

```
[ Web Browser (Presenter Laptop / Host) ]
                  |
             HTTP Port 5000
                  v
[ VM 2: Isolated NOC Web Server (web/noc_dashboard.py) ]
                  |
        Internal Process / CLI Execution
                  v
[ VM 2: Mininet Hosts (h_gamer1, h_rage, h_victim, h_bot1, h_game) ]
```

### Module Features & Parameter Controls
* **Act 1 (Baseline CS 1.6 Session):** 1-click trigger to launch `h_game` UDP 27015 echo server and `h_gamer1` 64-tick client. Allows adjusting client tickrate (32, 64, 128 tick).
* **Act 2 (Direct Rage DoS & Micro-Quarantine):** Launch high-rate UDP 27015 flood from `h_rage` and trigger the SDN Edge Micro-Quarantine.
* **Act 3 (Targeted Subscriber Choke):** Flood victim `h_victim`'s ADSL downlink to demonstrate modem bufferbloat and trigger the Ingress Shield.
* **Act 4 (Indirect Crossfire Attack):** Coordinate multiple bot flows against decoy servers to choke transit bottleneck $s_1 \leftrightarrow s_5$ without alerting the game server; trigger dynamic SDN flow rerouting with one click.
* **Live Console Output:** Real-time log console streaming packet loss, latency stats, and controller responses directly into the browser.

### How to Run in Isolation on VM 2
```bash
# On VM 2 (Mininet VM), run in a separate terminal:
python3 web/noc_dashboard.py

# Access from your browser:
# http://localhost:5000  (or http://<VM2_IP>:5000)
```

### Team Assignment Recommendation
* **Assigned Role:** *Interactive Web & Scenario Automation Engineer* (Member 3 or 4).
* **Responsibilities:**
  1. Own the `web/` directory and ensure the dashboard launches cleanly on VM 2 alongside Mininet.
  2. Customize the UI parameters (slider for flood rate, target IP dropdowns, custom durations).
  3. Lead the live interactive demonstration during the presentation, clicking scenario buttons in the web dashboard while another member explains the architecture slides!

