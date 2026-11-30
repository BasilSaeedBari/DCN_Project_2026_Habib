# Graph Report - Project  (2026-11-30)

## Corpus Check
- 34 files · ~76,911 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 2, .pptx 1, .controller 1)

## Summary
- 333 nodes · 646 edges · 21 communities (14 shown, 7 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 126 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Research Cluster: Bandwidth Management
- SDN Research & Code Cluster 1
- Research Acquisition & Analysis
- Research Cluster: Access Control & Securit
- SDN Research & Code Cluster 4
- NOC Dashboard Handler
- SDN Research & Code Cluster 6
- Presentation Generator
- SDN Research & Code Cluster 8
- SDN Research & Code Cluster 9
- SDN Research & Code Cluster 10
- SDN Research & Code Cluster 11
- SDN Research & Code Cluster 12
- SDN Research & Code Cluster 13
- SDN Research & Code Cluster 14
- SDN Research & Code Cluster 15
- SDN Research & Code Cluster 16
- SDN Research & Code Cluster 17
- SDN Research & Code Cluster 19
- SDN Research & Code Cluster 20

## God Nodes (most connected - your core abstractions)
1. `Technique: QoS` - 33 edges
2. `Technique: load balancing` - 19 edges
3. `Controller: Ryu` - 16 edges
4. `PTCLFlashFiberOrchestrator` - 13 edges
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
- `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/08_2020_2004.11986.pdf → reports.md
- `[P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec...` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/16_2025_2511.05156.pdf → reports.md
- `[P19 2026] Resource versus Responsiveness: Benchmarking SDN Controller Runtimes for...` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/19_2026_2609.35585.pdf → reports.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Replicated Academic Papers in PTCL FlashFiber SDN** — ptcl_flashfiber_2026_arch, paper_02_2609_05701, paper_08_2004_11986 [EXTRACTED 1.00]

## Communities (21 total, 7 thin omitted)

### Community 0 - "Research Cluster: Bandwidth Management"
Cohesion: 0.09
Nodes (56): Controller: Faucet, Controller: Floodlight, Controller: ODL, Controller: ONOS, Controller: OpenDaylight, Controller: POX, Controller: Ryu, SDN Domain: Bandwidth Management (+48 more)

### Community 1 - "SDN Research & Code Cluster 1"
Cohesion: 0.07
Nodes (15): FlowSample, RollingEntropyTracker, SecurityAlert, XAISDNDetector, ActiveFlow, CFRRLTrafficEngineer, RerouteDecision, ControlAction (+7 more)

### Community 2 - "Research Acquisition & Analysis"
Cohesion: 0.07
Nodes (12): extract_pdf_text(), extract_quantitative_findings(), find_matches(), main(), download_pdf(), fetch_arxiv_domain(), main(), sanitize_filename() (+4 more)

### Community 3 - "Research Cluster: Access Control & Securit"
Cohesion: 0.12
Nodes (23): SDN Domain: Access Control & Security, SDN Domain: Anomaly Detection, SDN Domain: DDoS Detection & Protection, [P01 2023] Detection of DDoS Attacks in Software Defined Networking Using Machine L..., [P02 2026] XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Re..., [P03 2020] SOM-based DDoS Defense Mechanism using SDN for the Internet of Things, [P04 2025] Proactive DDoS Detection and Mitigation in Decentralized Software-Define..., [P05 2026] Intelligent Detection and Mitigation of Carpet-Bombing DDoS Attacks in S... (+15 more)

### Community 4 - "SDN Research & Code Cluster 4"
Cohesion: 0.15
Nodes (10): build_counter_sample(), build_flow_sample(), build_raw_eth_ipv4_frame(), ip_bytes(), main(), read_live_mode(), create_ptcl_flashfiber_topology(), run_crossfire_lfa() (+2 more)

### Community 7 - "Presentation Generator"
Cohesion: 0.23
Nodes (5): add_card(), add_header(), add_metric_box(), build_presentation(), create_slide()

### Community 8 - "SDN Research & Code Cluster 8"
Cohesion: 0.18
Nodes (11): caddy, caddy.reverse_proxy, container_name, depends_on, environment, image, labels, networks (+3 more)

### Community 10 - "SDN Research & Code Cluster 10"
Cohesion: 0.22
Nodes (9): container_name, depends_on, environment, image, networks, privileged, restart, volumes (+1 more)

### Community 11 - "SDN Research & Code Cluster 11"
Cohesion: 0.33
Nodes (5): name, services, version, volumes, dcnp_results

### Community 12 - "SDN Research & Code Cluster 12"
Cohesion: 0.53
Nodes (6): context, dockerfile, build, build, build, build

### Community 13 - "SDN Research & Code Cluster 13"
Cohesion: 0.33
Nodes (6): networks, proxy-net, sdn-lab-net, external, driver, name

### Community 14 - "SDN Research & Code Cluster 14"
Cohesion: 0.33
Nodes (6): container_name, image, networks, profiles, restart, opendaylight

### Community 15 - "SDN Research & Code Cluster 15"
Cohesion: 0.33
Nodes (6): container_name, environment, image, networks, restart, sdn-controller

### Community 16 - "SDN Research & Code Cluster 16"
Cohesion: 0.33
Nodes (6): sflow-rt, container_name, environment, image, networks, restart

## Knowledge Gaps
- **3 isolated node(s):** `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 113 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Technique: QoS` connect `Research Cluster: Bandwidth Management` to `Research Cluster: Access Control & Securit`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Technique: QoS` (e.g. with `[P07 2021] SDN-Based Intrusion Detection System for Early Detection and Mitigation ...` and `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN`) actually correct?**
  _`Technique: QoS` has 33 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Research Cluster: Bandwidth Management` be split into smaller, more focused modules?**
  _Cohesion score 0.08653353814644137 - nodes in this community are weakly interconnected._
- **Why does `MininetPTYManager` connect `SDN Research & Code Cluster 6` to `NOC Dashboard Handler`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Technique: load balancing` (e.g. with `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` and `[P10 2021] Boosting performance for software defined networks from traffic engineer...`) actually correct?**
  _`Technique: load balancing` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `SDN Research & Code Cluster 1` be split into smaller, more focused modules?**
  _Cohesion score 0.07199032062915911 - nodes in this community are weakly interconnected._