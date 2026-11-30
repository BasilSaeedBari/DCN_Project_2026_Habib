# Software Requirements Specification (SRS)
## Modern PTCL FlashFiber (2026) SDN-Enabled Network Orchestration System

> **Standard:** IEEE 830 / ISO/IEC/IEEE 29148 Inspired Specification  
> **Course:** Data Communication and Networking (DCN) — Fall 2026, Habib University  
> **Companion Packet Tracer Topology Reference:** [`topology/dcnproject.pkt`](../topology/dcnproject.pkt)

---

## 1. Purpose & Problem Reframing (2010 ADSL → 2026 PTCL FlashFiber)

Legacy PTCL 2010 ADSL modeling (2 Mbps symmetric bottlenecks) no longer reflects Pakistan's modern residential broadband landscape, where **PTCL FlashFiber (FTTH / GPON / XGS-PON)** delivers 50 Mbps, 100 Mbps, 250 Mbps, and 1 Gbps plans. However, **faster residential fiber does not eliminate network failures — it shifts and amplifies them**:

| Modern FlashFiber Bottleneck / Threat Point | Physical / Architectural Root Cause (2026) | Impact on Subscribers & ISP |
| :--- | :--- | :--- |
| **F1. GPON Shared Upstream Contention** | GPON PON port shares **1.244 Gbps upstream** across 32–64 ONTs (1:32/1:64 split). Compromised 250 Mbps–1 Gbps ONTs easily saturate the OLT uplink. | Neighbouring gamers, VoIP, and telehealth users on the same PON splitter suffer 5–10× jitter and >15% packet loss. |
| **F2. High-Speed Crossfire / Carpet-Bombing LFA** | Compromised 100–250 Mbps FlashFiber ONTs act as high-amplification bots targeting **PIE Core optical trunks** or **Submarine Cable Gateways** (SEA-ME-WE / PEACE / TW1) via decoy flows. | International gaming, cloud apps, and CDN fetches degrade nationwide even though no single target host looks overwhelmed. |
| **F3. BNG / Peering Microbursts & Bufferbloat** | Speed-mismatch aggregation (1 Gbps fiber flows converging onto 10G BNG/peering queues) with elephant 4K/8K streaming and cloud backup bursts. | Tail latency spikes from ~12 ms to >150 ms for latency-sensitive mice flows despite high average link capacity. |
| **F4. East-West Lateral & Compromised ONT Spoofing** | Lack of ingress micro-segmentation at the BNG/OLT edge allows compromised residential CPEs to flood peer subscribers or spoof ICMP/UDP control probes. | Targeted subscriber DoS and control-plane packet-in storms. |

---

## 2. Expected Closed-Loop SDN Pipeline Mapping

Every requirement maps strictly to the course project's required 6-stage SDN pipeline:

`Mininet Topology -> OpenFlow Switches -> External SDN Controller -> SDN Application / Monitoring Logic -> Network Control Action -> Performance Evaluation`

1. **Mininet Topology:** `topology/ptcl_flashfiber_topo.py` — GPON OLT switches (`s_olt_khi`, `s_olt_lhr`), Metro BNG/PE switches (`s_bng_khi`, `s_bng_lhr`), PIE Optical Core (`s_pie_khi`, `s_pie_lhr`), and Submarine/CDN Gateway (`s_gw_sub`).
2. **OpenFlow Switches:** Open vSwitch (OVS) running **OpenFlow 1.3** multi-table pipeline (Table 0: Packet Hygiene & Zero-Trust Ingress; Table 1: XAI-SDN Security Quarantine/Metering; Table 2: CFR-RL Elephant Traffic Engineering; Table 3: Default ECMP / QoS Forwarding).
3. **External SDN Controller:** OpenDaylight (ODL) via RESTCONF Northbound API (with direct `ovs-ofctl` fallback and local discrete-event verification harness).
4. **SDN Application / Monitoring Logic:**
   - **sFlow-RT Telemetry Collector** (per-interface utilization, flow tuples, packet sizes, IAT).
   - **Paper 1 Implementation — XAI-SDN** (`controller/papers/paper1_xai_sdn.py`, Ahmad et al., 2026, arXiv:2609.05701): O(1) rolling 8-metric Shannon entropy + Random Forest classifier + SHAP-style feature attribution.
   - **Paper 2 Implementation — CFR-RL** (`controller/papers/paper2_cfr_rl.py`, Zhang et al., 2020, arXiv:2004.11986): RL-guided critical elephant-flow selection (top-K flows) + Min-Max Link Utilization (MLU) multipath rerouting.
5. **Network Control Action:** Automated OpenFlow 1.3 flow-mod (`DROP`, `METER`, `OUTPUT:alt_port`, `SET_QUEUE`) pushed via ODL RESTCONF / OVS.
6. **Performance Evaluation:** Quantitative before-vs-after comparison (`evaluation/flashfiber_simulator.py`, `evaluation/EVALUATION_REPORT.md`) measuring latency (mean & p95), packet loss (%), Maximum Link Utilization (MLU), goodput, detection latency, F1 score, and OpenFlow TCAM rule count.

---

## 3. Functional Requirements (FR)

| ID | Requirement | Verification Method |
| :--- | :--- | :--- |
| **FR-01** | The topology shall model PTCL FlashFiber GPON OLT split contention, Metro BNG aggregation, Karachi/Lahore PIE optical trunks, and Submarine/CDN gateways. | Inspection of `ptcl_flashfiber_topo.py` & simulator link table |
| **FR-02** | The system shall collect sliding-window flow telemetry (src/dst IP, ports, protocol, bytes, packets, IAT, link utilization). | Telemetry unit & integration logs |
| **FR-03** | **XAI-SDN (Paper 1)** shall compute all 8 rolling Shannon entropy metrics in O(1) per window update and classify flows into `BENIGN`, `GPON_UPSTREAM_FLOOD`, `VOLUMETRIC_DDOS`, or `CROSSFIRE_LFA`. | Classification F1 / accuracy metrics in evaluation |
| **FR-04** | **XAI-SDN (Paper 1)** shall output per-detection feature attribution scores (explainability report) explaining *why* a flow was quarantined or rate-limited. | JSON/Markdown NOC attribution logs |
| **FR-05** | **CFR-RL (Paper 2)** shall select only the top-$K$ critical elephant flows (10%–25% of total traffic) for rerouting, leaving mice flows on the shortest low-latency path. | TCAM rule count & rerouted traffic share metric |
| **FR-06** | **CFR-RL (Paper 2)** shall compute alternate OpenFlow forwarding paths that minimize Maximum Link Utilization (MLU) across PIE/Submarine trunks. | MLU reduction before vs. after |
| **FR-07** | The orchestrator shall push OpenFlow 1.3 rules via OpenDaylight RESTCONF with automatic OVS fallback and zero collateral drop of legitimate traffic. | Flow-mod audit & legitimate goodput retention |

---

## 4. Non-Functional Requirements (NFR)

| ID | Category | Target |
| :--- | :--- | :--- |
| **NFR-01** | **Detection Latency** | XAI-SDN flags GPON/DDoS/Crossfire anomalies within $\le 2$ telemetry windows ($\le 2\text{ s}$). |
| **NFR-02** | **Gaming / VoIP SLA** | Maintain p95 latency $< 35\text{ ms}$ and packet loss $< 1\%$ for legitimate mice flows under active attack. |
| **NFR-03** | **TCAM Efficiency** | CFR-RL reroutes $\le 25\%$ of flows (critical elephants only), preventing switch flow-table exhaustion. |
| **NFR-04** | **Explainability** | Every automated mitigation action includes top-3 contributing entropy/flow features for NOC auditability. |
| **NFR-05** | **Reproducibility** | All 61 papers, simulation runs, charts, and knowledge graph builds are reproducible via versioned Python scripts. |
