# Project Handoff & Phased Execution Tracker

> **Purpose:** Persistent state tracker for multi-session / multi-agent continuity. Any agent resuming this project should read this file first to see completed phases, artifacts, git commits, and exact next steps.

## Project Goal
Design, implement, and validate a modern **PTCL FlashFiber (2026 FTTH/GPON)** SDN-enabled network architecture for the Habib University DCN (Fall 2026) course project, grounded in a **61-paper literature review (2020–2026)**, connected via **graphify**, documented with **Software Engineering notations (UML, SRS, ADRs)**, and validated by replicating **2 academic paper implementations** in the SDN pipeline:

`Mininet Topology -> OpenFlow Switches -> External SDN Controller -> SDN Application / Monitoring Logic -> Network Control Action -> Performance Evaluation`

---

## Phase Tracker

| Phase | Scope | Status | Key Deliverables |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Handoff framework & 50+ paper acquisition (2020–2026) | `DONE` | `HANDOFF.md`, `scripts/fetch_papers.py`, 61 PDFs in `research/papers/`, `research/papers_metadata.json` |
| **Phase 2** | Paper analysis, `reports.md`, & `graphify` knowledge graph | `DONE` | `scripts/analyze_papers.py`, `scripts/generate_reports_and_graph.py`, `reports.md` (61 papers), `research/papers_extracted.json`, `graphify-out/` (214 nodes, 428 edges) |
| **Phase 3** | Modern PTCL FlashFiber re-architecture & SE documentation | `DONE` | `docs/SRS.md`, `docs/ARCHITECTURE.md` (UML diagrams), `docs/ADRs.md`, `topology/dcnproject.pkt` reference |
| **Phase 4** | FlashFiber Mininet topology, traffic profiles & baseline simulation | `DONE` | `topology/ptcl_flashfiber_topo.py`, `traffic/flashfiber_traffic.py`, `evaluation/flashfiber_simulator.py` |
| **Phase 5** | Replicate 2 academic papers, integrate, simulate Before vs. After, final graphify & docs | `DONE` | `controller/papers/paper1_xai_sdn.py`, `controller/papers/paper2_cfr_rl.py`, `controller/ptcl_flashfiber_orchestrator.py`, `evaluation/EVALUATION_REPORT.md`, SVG charts, updated `README.md` & `graphify-out/` |

---

## Environment Notes
- **Host OS:** Windows (no WSL installed). Mininet + OVS + OpenDaylight + sFlow-RT scripts target the 2-VM Linux deployment (`setup_vm1_controller.sh`, `setup_vm2_mininet.sh`).
- **Local Verification:** A deterministic Python packet/flow-level discrete-event evaluation harness (`evaluation/flashfiber_simulator.py`) mirrors the exact OpenFlow 1.3 pipeline, controller RESTCONF/flow-table logic, and telemetry loop so Before vs. After evaluations can be executed and verified directly on Windows as well as on Linux Mininet VMs.
- **Python (with graphify):** `C:\Users\Basil Saeed Bari\AppData\Local\Python\pythoncore-3.14-64\python.exe` (saved in `graphify-out/.graphify_python`).
- **Companion Packet Tracer File:** Copied from `c:\Users\Basil Saeed Bari\Downloads\dcnproject.pkt` to `topology/dcnproject.pkt`.
- **Git Policy:** Downloaded raw PDFs (`research/papers/*.pdf`) are gitignored to avoid GitHub binary bloat, while `scripts/fetch_papers.py` and `research/papers_metadata.json` are committed for 100% reproducibility. Commit and push at the end of every phase.

---

## Resume Instructions for Next Agent
1. Check the **Phase Tracker** above and `git log -n 5 --oneline`.
2. Verify `graphify-out/.graphify_python` exists before running graphify commands.
3. Continue from the first `IN_PROGRESS` or `PENDING` phase.
