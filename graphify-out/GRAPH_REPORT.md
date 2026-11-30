# Graph Report - Project  (2026-11-30)

## Corpus Check
- 32 files · ~74,041 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 2, .pptx 1, .controller 1)

## Summary
- 301 nodes · 577 edges · 21 communities (16 shown, 5 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 123 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SDN Research & Code Cluster 0
- Research Cluster: Bandwidth Management
- NOC Dashboard Handler
- Research Cluster: Access Control & Securit
- Research Cluster: Intent-Based Networking
- SDN Research & Code Cluster 5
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
- `[P18 2023] DENIS-SDN: Software-Defined Network Slicing Solution for Dense and Ultra...` --conceptually_related_to--> `Technique: QoS`  [INFERRED]
  research/papers/18_2023_2312.13662.pdf → reports.md
- `[P50 2022] Secure Time-Sensitive Software-Defined Networking in Vehicles` --conceptually_related_to--> `Technique: QoS`  [INFERRED]
  research/papers/51_2022_2201.00589.pdf → reports.md
- `[P61 2025] INSIGHT: A Survey of In-Network Systems for Intelligent, High-Efficiency...` --conceptually_related_to--> `Technique: QoS`  [INFERRED]
  research/papers/63_2025_2505.24269.pdf → reports.md
- `[P54 2020] Model Checking Software-Defined Networks with Flow Entries that Time Out...` --conceptually_related_to--> `Technique: load balancing`  [INFERRED]
  research/papers/55_2020_2008.06149.pdf → reports.md
- `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` --conceptually_related_to--> `Technique: entropy`  [INFERRED]
  research/papers/08_2020_2004.11986.pdf → reports.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Replicated Academic Papers in PTCL FlashFiber SDN** — ptcl_flashfiber_2026_arch, paper_02_2609_05701, paper_08_2004_11986 [EXTRACTED 1.00]

## Communities (21 total, 5 thin omitted)

### Community 0 - "SDN Research & Code Cluster 0"
Cohesion: 0.07
Nodes (15): FlowSample, RollingEntropyTracker, SecurityAlert, XAISDNDetector, ActiveFlow, CFRRLTrafficEngineer, RerouteDecision, ControlAction (+7 more)

### Community 1 - "Research Cluster: Bandwidth Management"
Cohesion: 0.12
Nodes (39): Controller: Faucet, Controller: POX, Controller: Ryu, SDN Domain: Bandwidth Management, SDN Domain: Load Balancing, SDN Domain: Network Monitoring & Telemetry, SDN Domain: Traffic Engineering, [P04 2025] Proactive DDoS Detection and Mitigation in Decentralized Software-Define... (+31 more)

### Community 2 - "NOC Dashboard Handler"
Cohesion: 0.08
Nodes (10): extract_pdf_text(), extract_quantitative_findings(), find_matches(), main(), download_pdf(), fetch_arxiv_domain(), main(), sanitize_filename() (+2 more)

### Community 3 - "Research Cluster: Access Control & Securit"
Cohesion: 0.12
Nodes (22): Controller: Floodlight, SDN Domain: Access Control & Security, SDN Domain: Anomaly Detection, SDN Domain: DDoS Detection & Protection, [P01 2023] Detection of DDoS Attacks in Software Defined Networking Using Machine L..., [P02 2026] XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Re..., [P03 2020] SOM-based DDoS Defense Mechanism using SDN for the Internet of Things, [P05 2026] Intelligent Detection and Mitigation of Carpet-Bombing DDoS Attacks in S... (+14 more)

### Community 4 - "Research Cluster: Intent-Based Networking"
Cohesion: 0.23
Nodes (18): Controller: ODL, Controller: ONOS, Controller: OpenDaylight, SDN Domain: Intent-Based Networking, SDN Domain: QoS Management, [P09 2024] Prioritized Multi-Tenant Traffic Engineering for Dynamic QoS Provisionin..., [P16 2025] SmartSecChain-SDN: A Blockchain-Integrated Intelligent Framework for Sec..., [P18 2023] DENIS-SDN: Software-Defined Network Slicing Solution for Dense and Ultra... (+10 more)

### Community 5 - "SDN Research & Code Cluster 5"
Cohesion: 0.19
Nodes (4): create_ptcl_flashfiber_topology(), run_crossfire_lfa(), run_gaming_mice_client(), run_gpon_upstream_flood()

### Community 6 - "SDN Research & Code Cluster 6"
Cohesion: 0.16
Nodes (4): build_connected_graph(), build_reports_md(), main(), slug()

### Community 7 - "Presentation Generator"
Cohesion: 0.23
Nodes (5): add_card(), add_header(), add_metric_box(), build_presentation(), create_slide()

### Community 8 - "SDN Research & Code Cluster 8"
Cohesion: 0.18
Nodes (11): caddy, caddy.reverse_proxy, container_name, depends_on, environment, image, labels, networks (+3 more)

### Community 10 - "SDN Research & Code Cluster 10"
Cohesion: 0.25
Nodes (8): container_name, environment, image, networks, privileged, restart, volumes, mininet-dataplane

### Community 11 - "SDN Research & Code Cluster 11"
Cohesion: 0.33
Nodes (5): name, services, version, volumes, dcnp_results

### Community 12 - "SDN Research & Code Cluster 12"
Cohesion: 0.33
Nodes (6): networks, proxy-net, sdn-lab-net, external, driver, name

### Community 13 - "SDN Research & Code Cluster 13"
Cohesion: 0.33
Nodes (6): container_name, image, networks, profiles, restart, opendaylight

### Community 14 - "SDN Research & Code Cluster 14"
Cohesion: 0.33
Nodes (6): container_name, environment, image, networks, restart, sdn-controller

### Community 15 - "SDN Research & Code Cluster 15"
Cohesion: 0.33
Nodes (6): sflow-rt, container_name, environment, image, networks, restart

### Community 16 - "SDN Research & Code Cluster 16"
Cohesion: 0.60
Nodes (5): context, dockerfile, build, build, build

## Knowledge Gaps
- **3 isolated node(s):** `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 105 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Technique: QoS` connect `Research Cluster: Bandwidth Management` to `Research Cluster: Access Control & Securit`, `Research Cluster: Intent-Based Networking`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Technique: QoS` (e.g. with `[P07 2021] SDN-Based Intrusion Detection System for Early Detection and Mitigation ...` and `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN`) actually correct?**
  _`Technique: QoS` has 33 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Controller: Faucet`, `[P37 2022] A Novel Approach To Network Intrusion Detection System Using Deep Learni...`, `[P42 2020] A Software-Defined Networking approach for congestion control in Opportu...` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SDN Research & Code Cluster 0` be split into smaller, more focused modules?**
  _Cohesion score 0.07199032062915911 - nodes in this community are weakly interconnected._
- **Why does `services` connect `SDN Research & Code Cluster 11` to `SDN Research & Code Cluster 8`, `SDN Research & Code Cluster 10`, `SDN Research & Code Cluster 13`, `SDN Research & Code Cluster 14`, `SDN Research & Code Cluster 15`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Technique: load balancing` (e.g. with `[P08 2020] CFR-RL: Traffic Engineering with Reinforcement Learning in SDN` and `[P10 2021] Boosting performance for software defined networks from traffic engineer...`) actually correct?**
  _`Technique: load balancing` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `Research Cluster: Bandwidth Management` be split into smaller, more focused modules?**
  _Cohesion score 0.11517165005537099 - nodes in this community are weakly interconnected._