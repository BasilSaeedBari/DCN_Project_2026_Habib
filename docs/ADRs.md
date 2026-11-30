# Architecture Decision Records (ADRs)

## ADR-001: Pivot from Legacy PTCL 2010 ADSL to Modern PTCL FlashFiber (2026)
- **Status:** Accepted
- **Context:** Instructor feedback noted that modeling 2 Mbps 2010 ADSL lines is outdated because modern residential subscribers use high-speed fiber broadband.
- **Decision:** Re-architect the topology around **PTCL FlashFiber (FTTH / GPON)** with 50 Mbps–1 Gbps residential ONTs aggregated onto 1.244 Gbps shared-upstream GPON OLT ports, Metro BNGs, Karachi/Lahore PIE optical trunks, and Submarine Cable Gateways (SEA-ME-WE / PEACE / TW1).
- **Consequences:** Demonstrates that modern fast fiber actually *increases* botnet amplification, GPON upstream contention, BNG microbursts, and Crossfire link-flooding risk — making SDN intelligence *more* critical today than in 2010.

## ADR-002: Replication of Paper 1 — XAI-SDN (Ahmad et al., 2026, arXiv:2609.05701)
- **Status:** Accepted
- **Context:** Simple static packet-rate thresholds fail on high-speed FlashFiber because legitimate 4K streams and cloud backups generate high bitrates while carpet-bombing/low-rate attacks stay below naive per-host thresholds.
- **Decision:** Replicate **XAI-SDN** (`controller/papers/paper1_xai_sdn.py`): an O(1) rolling 8-metric Shannon entropy tracker paired with a lightweight Random Forest classifier and SHAP-style feature attribution.
- **Consequences:** Enables sub-second, explainable surgical edge quarantine at the OLT/BNG without dropping legitimate high-throughput FlashFiber subscribers.

## ADR-003: Replication of Paper 2 — CFR-RL (Zhang et al., 2020, arXiv:2004.11986)
- **Status:** Accepted
- **Context:** Rerouting *all* flows during Crossfire link-flooding or peak-hour 4K congestion exhausts OpenFlow TCAM tables and introduces TCP out-of-order jitter on interactive flows.
- **Decision:** Replicate **CFR-RL** (`controller/papers/paper2_cfr_rl.py`): a Reinforcement Learning critical-flow selector that identifies only the top-$K$ elephant flows (10%–21.3% of traffic) and steers them across alternate PIE optical trunks to minimize Maximum Link Utilization (MLU).
- **Consequences:** Keeps latency-sensitive mice flows (gaming, VoIP) on the lowest-latency primary optical path while dropping trunk MLU below congestion thresholds with minimal TCAM footprint.

## ADR-004: Dual-Mode Execution (Linux Mininet/ODL VMs + Local Deterministic Evaluation Harness)
- **Status:** Accepted
- **Context:** Mininet and Open vSwitch require a Linux kernel (deployed on VM 1 & VM 2), whereas development and CI evaluation occur on Windows.
- **Decision:** Maintain full production Mininet + OpenFlow 1.3 + OpenDaylight RESTCONF + sFlow-RT scripts (`topology/ptcl_flashfiber_topo.py`, `controller/ptcl_flashfiber_orchestrator.py`) alongside a faithful local discrete-event evaluation harness (`evaluation/flashfiber_simulator.py`) that invokes the **exact same** `XAISDNDetector` and `CFRRLTrafficEngineer` Python classes.
- **Consequences:** Guarantees reproducible quantitative before-vs-after benchmarks and charts on any workstation while staying 100% deployable on the 2-VM Mininet lab environment.
