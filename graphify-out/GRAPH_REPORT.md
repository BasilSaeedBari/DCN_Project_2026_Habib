# Graph Report - Project  (2026-11-30)

## Corpus Check
- 31 files · ~69,717 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 1, .pptx 1, .csv 1)

## Summary
- 286 nodes · 595 edges · 14 communities (7 shown, 7 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 124 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Research Cluster: Bandwidth Management
- Traffic & Attack Simulator
- SDN Research & Code Cluster 2
- Research Acquisition & Analysis
- Research Cluster: Access Control & Securit
- SDN Orchestrator & Mitigations
- Research Cluster: Anomaly Detection
- Presentation Generator
- SDN Research & Code Cluster 8
- NOC Dashboard Handler
- SDN Research & Code Cluster 10
- SDN Research & Code Cluster 12
- SDN Research & Code Cluster 13

## God Nodes (most connected - your core abstractions)
1. `Technique: QoS` - 33 edges
2. `Technique: load balancing` - 19 edges
3. `Controller: Ryu` - 16 edges
4. `PTCLFlashFiberOrchestrator` - 13 edges
5. `PTCLSDNOrchestrator` - 12 edges
6. `Technique: reinforcement learning` - 12 edges
7. `Technique: entropy` - 11 edges
8. `Technique: random forest` - 11 edges
9. `Technique: intent` - 11 edges
10. `Controller: ONOS` - 11 edges

## Surprising Connections (you probably didn't know these)
- `[P50 2022] Secure Time-Sensitive Software-Defined Networking in Vehicles` --conceptually_related_to--> `Technique: QoS`  [INFERRED]
  research/papers/51_2022_2201.00589.pdf → reports.md
- `[P54 2020] Model Checking Software-Defined Networks with Flow Entries that Time Out...` --conceptually_related_to--> `Technique: load balancing`  [INFERRED]
  research/papers/55_2020_2008.06149.pdf → reports.md
- `PTCLSDNOrchestrator` --conceptually_related_to--> `PTCL FlashFiber 2026 SDN Architecture`  [INFERRED]
  controller/ptcl_sdn_orchestrator.py → reports.md
- `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/08_2020_2004.11986.pdf → reports.md
- `[P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec...` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/16_2025_2511.05156.pdf → reports.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Replicated Academic Papers in PTCL FlashFiber SDN** — ptcl_flashfiber_2026_arch, paper_02_2609_05701, paper_08_2004_11986 [EXTRACTED 1.00]

## Communities (14 total, 7 thin omitted)

### Community 0 - "Research Cluster: Bandwidth Management"
Cohesion: 0.10
Nodes (45): Controller: Faucet, Controller: Floodlight, Controller: POX, Controller: Ryu, SDN Domain: Bandwidth Management, SDN Domain: Load Balancing, SDN Domain: Network Monitoring & Telemetry, SDN Domain: QoS Management (+37 more)

### Community 1 - "Traffic & Attack Simulator"
Cohesion: 0.07
Nodes (11): create_ptcl_flashfiber_topology(), create_ptcl_pie_topology(), run_crossfire_lfa(), run_gaming_mice_client(), run_gpon_upstream_flood(), run_crossfire_attack(), run_game_client(), run_game_server() (+3 more)

### Community 2 - "SDN Research & Code Cluster 2"
Cohesion: 0.10
Nodes (12): FlowSample, RollingEntropyTracker, SecurityAlert, XAISDNDetector, ActiveFlow, CFRRLTrafficEngineer, RerouteDecision, ControlAction (+4 more)

### Community 3 - "Research Acquisition & Analysis"
Cohesion: 0.08
Nodes (15): main(), write_evaluation_report(), write_svg_line_chart(), extract_pdf_text(), extract_quantitative_findings(), find_matches(), main(), download_pdf() (+7 more)

### Community 4 - "Research Cluster: Access Control & Securit"
Cohesion: 0.18
Nodes (20): Controller: ODL, Controller: ONOS, Controller: OpenDaylight, SDN Domain: Access Control & Security, SDN Domain: Intent-Based Networking, [P09 2024] Prioritized Multi-Tenant Traffic Engineering for Dynamic QoS Provisionin..., [P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec..., [P19 2026] Resource versus Responsiveness: Benchmarking SDN Controller Runtimes for... (+12 more)

### Community 6 - "Research Cluster: Anomaly Detection"
Cohesion: 0.21
Nodes (14): SDN Domain: Anomaly Detection, SDN Domain: DDoS Detection & Protection, [P01 2023] Detection of DDoS Attacks in Software Defined Networking Using Machine L..., [P02 2026] XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Re..., [P04 2025] Proactive DDoS Detection and Mitigation in Decentralized Software-Define..., [P05 2026] Intelligent Detection and Mitigation of Carpet-Bombing DDoS Attacks in S..., [P06 2025] Optimizing DDoS Detection in SDNs Through Machine Learning Models, [P35 2026] Micro-Segmentation Anomaly Detection in Zero-Trust Software-Defined Netw... (+6 more)

### Community 7 - "Presentation Generator"
Cohesion: 0.18
Nodes (4): add_card(), add_header(), build_presentation(), create_slide()

## Knowledge Gaps
- **3 isolated node(s):** `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 85 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PTCLSDNOrchestrator` connect `SDN Orchestrator & Mitigations` to `Research Cluster: Bandwidth Management`, `Traffic & Attack Simulator`?**
  _High betweenness centrality (0.494) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Technique: QoS` (e.g. with `[P07 2021] SDN-Based Intrusion Detection System for Early Detection and Mitigation ...` and `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN`) actually correct?**
  _`Technique: QoS` has 33 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Research Cluster: Bandwidth Management` be split into smaller, more focused modules?**
  _Cohesion score 0.09714285714285714 - nodes in this community are weakly interconnected._
- **Why does `PTCL FlashFiber 2026 SDN Architecture` connect `Research Cluster: Bandwidth Management` to `SDN Orchestrator & Mitigations`, `Research Cluster: Anomaly Detection`?**
  _High betweenness centrality (0.411) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Technique: load balancing` (e.g. with `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` and `[P10 2021] Boosting performance for software defined networks from traffic engineer...`) actually correct?**
  _`Technique: load balancing` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `Traffic & Attack Simulator` be split into smaller, more focused modules?**
  _Cohesion score 0.07446808510638298 - nodes in this community are weakly interconnected._