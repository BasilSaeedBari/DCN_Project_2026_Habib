# Software Engineering Architecture & UML Design
## PTCL FlashFiber (2026) SDN Orchestration Platform

> **Notations Used:** UML 2.5 Component Diagram, Deployment Diagram, Class Diagram, Sequence Diagram, and OpenFlow 1.3 Pipeline State Machine (Mermaid).

---

## 1. End-to-End Pipeline & UML Component Diagram

```mermaid
flowchart LR
    subgraph DP["Data Plane (Mininet / OVS OpenFlow 1.3)"]
        ONT["FlashFiber ONTs\n(50M-1G Subscribers & IoT)"]
        OLT["GPON OLT Switches\n(s1: KHI-OLT, s2: LHR-OLT)\n1.244G Shared Upstream"]
        BNG["Metro BNG / PE\n(s3: KHI-BNG, s4: LHR-BNG)"]
        PIE["PIE Optical Core\n(s5: PIE-KHI, s6: PIE-LHR)"]
        GW["Submarine & CDN Gateway\n(s7: SEA-ME-WE / PEACE / CDN)"]
        ONT --> OLT --> BNG --> PIE --> GW
    end

    subgraph CP["External SDN Control Plane (VM 1)"]
        SFLOW["sFlow-RT Telemetry Collector\n(UDP 6343 / REST 8008)"]
        ODL["OpenDaylight Controller\n(OpenFlow 1.3: 6653 / RESTCONF: 8181)"]
    end

    subgraph APP["SDN Application & Monitoring Logic"]
        ORCH["PTCLFlashFiberOrchestrator"]
        P1["Paper 1: XAI-SDN Engine\n(O(1) 8-Entropy + RF + Attribution)"]
        P2["Paper 2: CFR-RL Engine\n(RL Critical Flow Selector + MLU Opt)"]
        ORCH --> P1
        ORCH --> P2
    end

    subgraph EVAL["Performance Evaluation & NOC"]
        DASH["NOC Dashboard / Telemetry UI"]
        SIM["Evaluation Harness & Charts\n(Latency, Loss, MLU, F1, TCAM)"]
    end

    DP -- "sFlow Samples" --> SFLOW
    SFLOW -- "Live Flow & Link Metrics" --> ORCH
    ORCH -- "OpenFlow 1.3 Flow-Mods\n(DROP / METER / REROUTE)" --> ODL
    ODL -- "OFPT_FLOW_MOD" --> DP
    ORCH --> DASH
    DP --> SIM
```

---

## 2. UML Deployment Diagram (Two-VM Production + Local Verification)

```mermaid
flowchart TB
    subgraph VM1["VM 1: Control & Telemetry Node (Ubuntu Linux)"]
        ODL_SVC["OpenDaylight Karaf\n:6653 OpenFlow | :8181 RESTCONF"]
        SFLOW_SVC["sFlow-RT\n:6343 Collector | :8008 REST"]
        ORCH_SVC["ptcl_flashfiber_orchestrator.py\n+ XAI-SDN + CFR-RL"]
        ORCH_SVC --> ODL_SVC
        ORCH_SVC --> SFLOW_SVC
    end

    subgraph VM2["VM 2: Data Plane & NOC Node (Ubuntu Linux)"]
        MN["Mininet + Open vSwitch\nptcl_flashfiber_topo.py"]
        TRAF["flashfiber_traffic.py\n(Gaming, 4K, GPON Flood, Crossfire)"]
        NOC["web/noc_dashboard.py\n:5000 HTTP UI"]
        MN --- TRAF
    end

    subgraph WIN["Local Evaluation Workstation (Windows / CI)"]
        EVAL_H["evaluation/flashfiber_simulator.py\nDeterministic Closed-Loop Harness"]
        PKT["topology/dcnproject.pkt\nPacket Tracer Reference"]
        GRAPH["graphify-out/graph.html\n61-Paper + Code Knowledge Graph"]
    end

    MN -- "OpenFlow 1.3 (TCP 6653)" --> ODL_SVC
    MN -- "sFlow v5 (UDP 6343)" --> SFLOW_SVC
```

---

## 3. UML Class Diagram (Orchestrator & Replicated Paper Modules)

```mermaid
classDiagram
    class PTCLFlashFiberOrchestrator {
        +str odl_ip
        +int odl_port
        +bool use_ovs_direct
        +XAISDNDetector xai_detector
        +CFRRLTrafficEngineer cfr_rl
        +dict active_flows
        +initialize_multitable_pipeline()
        +process_telemetry_window(window_stats) list~ControlAction~
        +push_odl_flow(node_id, table_id, flow_id, flow_dict) bool
        +apply_control_actions(actions)
    }

    class RollingEntropyTracker {
        +int window_size
        +dict~str, Counter~ histograms
        +update(flow_record)
        +compute_8_entropies() dict~str, float~
    }

    class XAISDNDetector {
        +RollingEntropyTracker tracker
        +RandomForestModel classifier
        +float entropy_drop_threshold
        +fit_synthetic_baseline()
        +analyze_window(flows) list~SecurityAlert~
        +explain_prediction(features) dict~str, float~
    }

    class CFRRLTrafficEngineer {
        +dict link_capacities
        +dict candidate_paths
        +float ml_target_threshold
        +int top_k_critical
        +dict~str, float~ policy_weights
        +select_critical_flows(flows, link_utils) list~Flow~
        +optimize_routing(critical_flows, link_utils) list~RerouteAction~
        +update_policy_reward(prev_mlu, new_mlu)
    }

    class ControlAction {
        +str action_type
        +str switch_id
        +int table_id
        +int priority
        +dict match
        +str instruction
        +str reason
        +dict attribution
    }

    PTCLFlashFiberOrchestrator *-- XAISDNDetector : composes (Paper 1)
    PTCLFlashFiberOrchestrator *-- CFRRLTrafficEngineer : composes (Paper 2)
    XAISDNDetector *-- RollingEntropyTracker : uses O(1) window
    XAISDNDetector ..> ControlAction : emits DROP/METER
    CFRRLTrafficEngineer ..> ControlAction : emits REROUTE
```

---

## 4. UML Sequence Diagram (Closed-Loop Attack & Congestion Response)

```mermaid
sequenceDiagram
    autonumber
    participant ONT as FlashFiber ONTs (Gaming + 4K + Botnet)
    participant OVS as OVS Switches (OLT/BNG/PIE)
    participant SF as sFlow-RT Telemetry
    participant P1 as XAI-SDN (Paper 1)
    participant P2 as CFR-RL (Paper 2)
    participant ODL as OpenDaylight Controller

    ONT->>OVS: Legitimate Gaming (UDP) + 4K Elephant (TCP) + GPON/Crossfire Flood
    OVS->>SF: Export sFlow v5 packet & interface samples
    SF->>P1: Deliver 1s sliding-window flow records
    P1->>P1: Update O(1) 8-Metric Shannon Entropy + RF Classify + SHAP Attribution
    alt Attack Detected (GPON Flood / Volumetric DDoS)
        P1->>ODL: Push Table 1 DROP/METER rule at Ingress OLT/BNG + Attribution Log
        ODL->>OVS: OFPT_FLOW_MOD (Surgical Edge Quarantine)
    end
    SF->>P2: Deliver Link Utilization Vector & Traffic Matrix
    alt Max Link Utilization > 70% (Crossfire LFA or 4K Elephant Burst)
        P2->>P2: RL Policy selects Top-K Critical Elephant Flows (10-21% traffic)
        P2->>P2: Compute Min-MLU alternate PIE optical path (s5 -> s6 -> s7)
        P2->>ODL: Push Table 2 REROUTE rule for selected elephants only
        ODL->>OVS: OFPT_FLOW_MOD (Preserve Mice on Shortest Path)
    end
    OVS-->>ONT: Gaming p95 latency recovers < 30ms; MLU drops below 70%
```

---

## 5. OpenFlow 1.3 Multi-Table Packet Processing State Machine

```mermaid
stateDiagram-v2
    [*] --> Table0_Hygiene: Packet Ingress at OLT/BNG
    Table0_Hygiene --> Drop_Invalid: Oversized ICMP / Spoofed Bogon
    Table0_Hygiene --> Table1_XAI_Security: Clean Packet (goto_table:1)
    Table1_XAI_Security --> Drop_Quarantine: XAI-SDN Attack Match (DROP)
    Table1_XAI_Security --> Meter_Throttle: Suspicious GPON Burst (METER)
    Table1_XAI_Security --> Table2_CFR_RL_TE: Benign Flow (goto_table:2)
    Table2_CFR_RL_TE --> Alt_PIE_Trunk: CFR-RL Critical Elephant (output:backup_port)
    Table2_CFR_RL_TE --> Table3_Default_ECMP: Normal / Mice Flow (goto_table:3)
    Table3_Default_ECMP --> Primary_Shortest_Path: Priority Queue (Gaming/VoIP) / ECMP
    Drop_Invalid --> [*]
    Drop_Quarantine --> [*]
    Meter_Throttle --> Table2_CFR_RL_TE
    Alt_PIE_Trunk --> [*]
    Primary_Shortest_Path --> [*]
```
