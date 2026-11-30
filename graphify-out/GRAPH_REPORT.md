# Graph Report - Project  (2026-11-30)

## Corpus Check
- 17 files · ~55,017 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 1, .pptx 1, .pkt 1)

## Summary
- 214 nodes · 428 edges · 11 communities (6 shown, 5 thin omitted)
- Extraction: 74% EXTRACTED · 26% INFERRED · 0% AMBIGUOUS · INFERRED: 111 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Research Cluster: Bandwidth Management
- Traffic & Attack Simulator
- Research Acquisition & Analysis
- Research Cluster: Access Control & Securit
- SDN Orchestrator & Mitigations
- Intent-Based Networking
- Presentation Generator
- NOC Dashboard Handler
- SDN Research & Code Cluster 8
- SDN Research & Code Cluster 9
- SDN Research & Code Cluster 10

## God Nodes (most connected - your core abstractions)
1. `Technique: QoS` - 33 edges
2. `Technique: load balancing` - 19 edges
3. `Controller: Ryu` - 16 edges
4. `PTCLSDNOrchestrator` - 12 edges
5. `Technique: reinforcement learning` - 12 edges
6. `Technique: entropy` - 11 edges
7. `Technique: random forest` - 11 edges
8. `Technique: intent` - 11 edges
9. `Controller: ONOS` - 11 edges
10. `[P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec...` - 11 edges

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

## Communities (11 total, 5 thin omitted)

### Community 0 - "Research Cluster: Bandwidth Management"
Cohesion: 0.10
Nodes (42): Controller: Faucet, Controller: Floodlight, Controller: POX, Controller: Ryu, SDN Domain: Bandwidth Management, SDN Domain: Load Balancing, SDN Domain: Network Monitoring & Telemetry, SDN Domain: QoS Management (+34 more)

### Community 1 - "Traffic & Attack Simulator"
Cohesion: 0.07
Nodes (7): create_ptcl_pie_topology(), run_crossfire_attack(), run_game_client(), run_game_server(), run_movie_server(), run_rage_dos(), run_targeted_player_dos()

### Community 2 - "Research Acquisition & Analysis"
Cohesion: 0.09
Nodes (12): extract_pdf_text(), extract_quantitative_findings(), find_matches(), main(), download_pdf(), fetch_arxiv_domain(), main(), sanitize_filename() (+4 more)

### Community 3 - "Research Cluster: Access Control & Securit"
Cohesion: 0.13
Nodes (22): SDN Domain: Access Control & Security, SDN Domain: Anomaly Detection, SDN Domain: DDoS Detection & Protection, [P01 2023] Detection of DDoS Attacks in Software Defined Networking Using Machine L..., [P02 2026] XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Re..., [P03 2020] SOM-based DDoS Defense Mechanism using SDN for the Internet of Things, [P04 2025] Proactive DDoS Detection and Mitigation in Decentralized Software-Define..., [P05 2026] Intelligent Detection and Mitigation of Carpet-Bombing DDoS Attacks in S... (+14 more)

### Community 5 - "Intent-Based Networking"
Cohesion: 0.28
Nodes (15): Controller: ODL, Controller: ONOS, Controller: OpenDaylight, SDN Domain: Intent-Based Networking, [P09 2024] Prioritized Multi-Tenant Traffic Engineering for Dynamic QoS Provisionin..., [P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec..., [P19 2026] Resource versus Responsiveness: Benchmarking SDN Controller Runtimes for..., [P20 2026] Rethinking Software-Defined Networking Link Discovery with Dynamic Rando... (+7 more)

### Community 6 - "Presentation Generator"
Cohesion: 0.18
Nodes (4): add_card(), add_header(), build_presentation(), create_slide()

## Knowledge Gaps
- **3 isolated node(s):** `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 70 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PTCLSDNOrchestrator` connect `SDN Orchestrator & Mitigations` to `Traffic & Attack Simulator`, `Research Cluster: Access Control & Securit`?**
  _High betweenness centrality (0.548) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Technique: QoS` (e.g. with `[P07 2021] SDN-Based Intrusion Detection System for Early Detection and Mitigation ...` and `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN`) actually correct?**
  _`Technique: QoS` has 33 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Research Cluster: Bandwidth Management` be split into smaller, more focused modules?**
  _Cohesion score 0.10175763182238667 - nodes in this community are weakly interconnected._
- **Why does `PTCL FlashFiber 2026 SDN Architecture` connect `Research Cluster: Access Control & Securit` to `Research Cluster: Bandwidth Management`, `SDN Orchestrator & Mitigations`?**
  _High betweenness centrality (0.462) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Technique: load balancing` (e.g. with `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` and `[P10 2021] Boosting performance for software defined networks from traffic engineer...`) actually correct?**
  _`Technique: load balancing` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `Traffic & Attack Simulator` be split into smaller, more focused modules?**
  _Cohesion score 0.07317073170731707 - nodes in this community are weakly interconnected._