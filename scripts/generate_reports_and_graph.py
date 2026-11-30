#!/usr/bin/env python3
"""
Phase 2 Generator:
1. Synthesizes all 61 analyzed 2020-2026 SDN/DCN papers from research/papers_extracted.json
   into a comprehensive reports.md at the repository root.
2. Uses graphify's engine (extract, build, cluster, analyze, report, export) to connect
   all 61 papers, 9 SDN domains, techniques, controllers, reports.md, and codebase AST nodes
   into graphify-out/graph.json, graphify-out/graph.html, and graphify-out/GRAPH_REPORT.md.
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.detect import detect
from graphify.export import to_html, to_json
from graphify.extract import collect_files, extract
from graphify.report import generate

EXTRACTED_PATH = Path("research/papers_extracted.json")
REPORT_OUT = Path("reports.md")
ROOT = Path(".").resolve()


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def build_reports_md(data: dict) -> str:
    papers = data["papers"]
    by_domain = defaultdict(list)
    year_counts = Counter()
    ctrl_counts = Counter()
    emu_counts = Counter()
    tech_counts = Counter()

    for p in papers:
        by_domain[p["domain"]].append(p)
        year_counts[p["year"]] += 1
        for c in p.get("controllers", []):
            ctrl_counts[c] += 1
        for e in p.get("emulators", []):
            emu_counts[e] += 1
        for t in p.get("techniques", []):
            tech_counts[t] += 1

    lines = [
        "# Comprehensive Literature Review & Research Findings Report (2020–2026)",
        "",
        "> **Course:** Data Communication and Networking (DCN) — Fall 2026, Habib University  ",
        "> **Scope:** Software-Defined Networking (SDN) across 9 core domains (2020–2026)  ",
        f"> **Corpus Analyzed:** **{len(papers)} open-access peer-reviewed / arXiv papers** downloaded locally in `research/papers/` (reproducible via [`scripts/fetch_papers.py`](scripts/fetch_papers.py)) and connected via [`graphify-out/graph.html`](graphify-out/graph.html).",
        "",
        "---",
        "",
        "## 1. Executive Summary & Corpus Statistics",
        "",
        f"To ground the modernization of our PTCL SDN architecture (transitioning from legacy 2010 ADSL to **2026 PTCL FlashFiber FTTH/GPON**), we systematically acquired, parsed, and analyzed **{len(papers)} research papers** published between **{min(year_counts)} and {max(year_counts)}** across nine SDN domains.",
        "",
        "### Distribution by Year",
        "| Year | Papers | Share |",
        "| :---: | :---: | :---: |",
    ]
    for yr in sorted(year_counts):
        pct = 100.0 * year_counts[yr] / len(papers)
        lines.append(f"| {yr} | {year_counts[yr]} | {pct:.1f}% |")

    lines += [
        "",
        "### Distribution by SDN Domain",
        "| SDN Domain | Papers | Dominant Mechanisms Observed |",
        "| :--- | :---: | :--- |",
    ]
    for dom, plist in by_domain.items():
        dom_tech = Counter(t for p in plist for t in p.get("techniques", []))
        top_t = ", ".join(k for k, _ in dom_tech.most_common(5)) or "SDN control plane, OpenFlow"
        lines.append(f"| **{dom}** | {len(plist)} | {top_t} |")

    top_ctrls = ", ".join(f"`{k}` ({v})" for k, v in ctrl_counts.most_common(6))
    top_emus = ", ".join(f"`{k}` ({v})" for k, v in emu_counts.most_common(6))
    top_techs = ", ".join(f"`{k}` ({v})" for k, v in tech_counts.most_common(10))

    lines += [
        "",
        "### Tooling & Methodology Landscape Across the 61 Papers",
        f"- **Most Referenced SDN Controllers:** {top_ctrls}",
        f"- **Most Referenced Emulators / Data Planes:** {top_emus}",
        f"- **Top Analytical & Control Techniques:** {top_techs}",
        "",
        "---",
        "",
        "## 2. Domain-by-Domain Synthesis & Key Research Findings",
        "",
    ]

    domain_insights = {
        "DDoS Detection & Protection": (
            "Modern SDN DDoS research (2020–2026) has moved sharply away from static packet-rate thresholds toward "
            "**entropy-guided lightweight ML** (e.g., XAI-SDN [Paper #02], achieving 99.9987% accuracy with O(1) rolling Shannon entropy + SHAP explainability), "
            "**decentralized proactive mitigation** [Paper #04], and **Carpet-Bombing / Link-Flooding defense** [Paper #05] that detects low-volume distributed attacks spread across residential subnets. "
            "For **PTCL FlashFiber**, this proves that faster GPON access links (100 Mbps–1 Gbps) actually *amplify* residential botnet strength, making edge-level explainable entropy + ML gating indispensable."
        ),
        "Traffic Engineering": (
            "Traffic Engineering (TE) papers converge on **selective critical-flow rerouting** rather than global flow reallocation, which otherwise exhausts OpenFlow TCAM tables and causes TCP packet reordering. "
            "Notably, **CFR-RL [Paper #08]** demonstrates that rerouting only **10%–21.3% of critical elephant flows** via Reinforcement Learning + LP/MCF achieves near-optimal Maximum Link Utilization (MLU) while outperforming heuristics by up to 12.2%. "
            "**Prioritized Multi-Tenant TE [Paper #09]** further shows OpenDaylight-driven dynamic QoS provisioning at high-speed optical/edge boundaries."
        ),
        "QoS Management": (
            "Recent QoS studies (2020–2026) emphasize **multi-class slicing** (`DENIS-SDN` [Paper #18]), **spatial flow-space encoding** [Paper #15], and **controller runtime responsiveness vs. resource trade-offs** [Paper #19, OpenDaylight benchmarking]. "
            "Key takeaway for FlashFiber: high nominal bandwidth does *not* eliminate tail latency during microbursts unless OpenFlow queues/meters separate latency-sensitive mice flows (gaming, VoIP, telehealth) from bulk elephant flows."
        ),
        "Load Balancing": (
            "Load balancing research spans both **data-plane multipath/server failover** ([Paper #24], [Paper #26]) and **control-plane controller load balancing** ([Paper #25] Transformer-DQN, [Paper #27] multi-threshold controller balancing, [Paper #23] safe load balancing). "
            "In a FlashFiber PIE backbone, combining VIP/anycast server balancing with congestion-aware transit path splitting prevents single-link collapse on submarine or peering uplinks."
        ),
        "Network Monitoring & Telemetry": (
            "OpenFlow polling alone introduces controller overhead; papers [Paper #28–#34] show that combining **sampled telemetry (sFlow / INT)** with targeted flow-admission monitoring ([Paper #30], [Paper #33]) enables sub-second visibility without saturating the control channel."
        ),
        "Anomaly Detection": (
            "2024–2026 anomaly detection papers prioritize **explainability (XAI)** and **zero-trust micro-segmentation** (`SDNGuardStack` [Paper #36], `Micro-Segmentation Anomaly Detection` [Paper #35], `MLDAS` [Paper #38], `Attribution-Driven XAI IDS` [Paper #40]). "
            "Operators increasingly reject black-box drops; attribution scores are required for ISP NOC auditability."
        ),
        "Bandwidth Management": (
            "Even on gigabit/5G/cloud links, **bufferbloat and transport-level congestion** persist at speed-mismatch boundaries (e.g., 1 Gbps fiber ONTs feeding shared 1.244 Gbps GPON upstream or 10G peering trunks). "
            "Papers [Paper #42–#48] evaluate **ECN-based SDN congestion control** [Paper #43], **edge-assisted congestion control** [Paper #45], and **DRL multicast routing** [Paper #48]."
        ),
        "Access Control & Security": (
            "Zero-Trust SDN (`ZT-SDN` [Paper #49], `B-DAC` [Paper #52] on OpenDaylight, and `Lightweight Zero Trust` [Paper #51]) enforces least-privilege east-west isolation at the ingress switch, preventing compromised residential ONTs/routers from conducting lateral scans or subscriber-to-subscriber choking."
        ),
        "Intent-Based Networking": (
            "Intent-Based Networking (IBN) papers ([Paper #55] `NetIntent`, [Paper #56] IP-Optical intent grooming, [Paper #59–#60]) translate high-level operator SLAs (e.g., *'Keep gaming latency < 30 ms and link utilization < 70%'*) into verifiable OpenDaylight/OpenFlow rules, while [Paper #58] warns against OpenFlow LLDP topology-poisoning attacks."
        ),
    }

    for dom, plist in by_domain.items():
        lines.append(f"### 2.{list(by_domain.keys()).index(dom)+1} {dom} ({len(plist)} Papers)")
        lines.append("")
        lines.append(domain_insights.get(dom, ""))
        lines.append("")
        for p in plist:
            first_author = p["authors"][0] if p["authors"] else "Unknown"
            et_al = " et al." if len(p["authors"]) > 1 else ""
            finding = p["quantitative_findings"][0] if p["quantitative_findings"] else (p["abstract"][:220] + "...")
            lines.append(
                f"- **[P{p['paper_num']:02d}] ({p['year']})** [{p['title']}]({p['abs_url']}) — *{first_author}{et_al}* (`arXiv:{p['arxiv_id']}`): {finding}"
            )
        lines.append("")

    lines += [
        "---",
        "",
        "## 3. Complete Catalog of All 61 Analyzed Papers (2020–2026)",
        "",
        "| ID | Year | Domain | Title & arXiv Link | Controllers / Tools | Key Techniques |",
        "| :---: | :---: | :--- | :--- | :--- | :--- |",
    ]
    for p in papers:
        ctrls = ", ".join((p.get("controllers") or []) + (p.get("emulators") or [])[:2]) or "SDN / OpenFlow"
        techs = ", ".join((p.get("techniques") or [])[:4]) or "SDN control"
        title_clean = p["title"].replace("|", "-")
        lines.append(
            f"| P{p['paper_num']:02d} | {p['year']} | {p['domain']} | [{title_clean}]({p['abs_url']}) (`{p['base_id']}`) | {ctrls} | {techs} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 4. Selection of 2 Academic Paper Implementations for PTCL FlashFiber (2026)",
        "",
        "From the 61 analyzed papers, we selected **two complementary, high-impact papers** that jointly cover **Security/Anomaly Mitigation** and **Traffic Engineering/QoS** on modern high-speed PTCL FlashFiber infrastructure:",
        "",
        "### Selected Paper 1: XAI-SDN (2026) — Explainable Entropy-Guided Real-Time DDoS Detection",
        "- **Citation:** Adeel Ahmad, Ali Akarma, Ahmad Ali, Hammad Muneer, Toqeer Ali Syed, *\"XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Real-Time DDoS Detection in Software Defined Networks\"*, arXiv:2609.05701v1 (2026). [Link](https://arxiv.org/abs/2609.05701v1) | Local PDF: `research/papers/02_2026_2609.05701.pdf`.",
        "- **Core Mechanism Replicated:**",
        "  1. **O(1) Rolling 8-Metric Shannon Entropy Engine:** Tracks sliding-window Shannon entropy over `src_ip`, `dst_ip`, `src_port`, `dst_port`, `protocol`, `packet_size`, `inter_arrival_time`, and `flow_flags`.",
        "  2. **Entropy-Guided Random Forest Classifier:** Classifies flow windows into `BENIGN`, `GPON_UPSTREAM_FLOOD`, `VOLUMETRIC_DDOS`, or `CROSSFIRE_LFA`.",
        "  3. **Explainable Feature Attribution (SHAP-style Tree Attribution):** Produces per-alert human-readable attributions for NOC operators before pushing surgical OpenFlow 1.3 drop/meter rules.",
        "- **How It Helps PTCL FlashFiber:** Stops compromised 250 Mbps–1 Gbps ONT botnets from saturating shared 1.244 Gbps GPON upstream splitters and BNG ingress queues in sub-second time without collateral blocking of legitimate subscribers.",
        "",
        "### Selected Paper 2: CFR-RL (2020) — Critical Flow Rerouting with Reinforcement Learning",
        "- **Citation:** Junjie Zhang, Minghao Ye, Zehua Guo, Chen-Yu Yen, H. Jonathan Chao, *\"CFR-RL: Traffic Engineering with Reinforcement Learning in SDN\"*, arXiv:2004.11986v1 (2020) / IEEE JSAC. [Link](https://arxiv.org/abs/2004.11986v1) | Local PDF: `research/papers/08_2020_2004.11986.pdf`.",
        "- **Core Mechanism Replicated:**",
        "  1. **Critical Flow Selection Policy (RL / Contextual Policy Gradient):** Observes the live Traffic Matrix (TM) and link utilization vector, selecting only the **top-K critical elephant flows** (10%–21.3% of traffic) rather than rerouting every flow.",
        "  2. **Multi-Path Flow Allocation Optimizer (Min-Max Link Utilization):** Computes optimal split ratios / alternate OpenFlow 1.3 paths across PIE optical trunks (Karachi Primary <-> Submarine Gateway vs. Lahore Backup Trunk) to minimize **Maximum Link Utilization (MLU)**.",
        "  3. **Low TCAM & Zero Reordering Overhead:** Leaves latency-sensitive mice flows (gaming, VoIP, telehealth) on the shortest low-latency path while steering only heavy elephant flows off congested trunks.",
        "- **How It Helps PTCL FlashFiber:** Eliminates Crossfire link-flooding congestion and 4K/8K elephant-flow microbursts on PTCL's PIE core and submarine gateway links while keeping OpenFlow flow-table footprint minimal.",
        "",
        "---",
        "",
        "## 5. Knowledge Graph Integration (`graphify`)",
        "",
        "All **61 papers**, **9 SDN domains**, **SDN controllers/tools**, **selected replication mechanisms**, and **codebase AST modules** are linked in the persistent knowledge graph:",
        "- Interactive visualization: [`graphify-out/graph.html`](graphify-out/graph.html)",
        "- Structured graph data: [`graphify-out/graph.json`](graphify-out/graph.json)",
        "- Structural audit report: [`graphify-out/GRAPH_REPORT.md`](graphify-out/GRAPH_REPORT.md)",
        "",
    ]
    return "\n".join(lines)


def build_connected_graph(data: dict):
    papers = data["papers"]
    # 1. Run AST extraction on current code files
    det = detect(ROOT)
    code_files = []
    for f in det.get("files", {}).get("code", []):
        p = Path(f)
        code_files.extend(collect_files(p) if p.is_dir() else [p])
    ast_res = extract(code_files, cache_root=ROOT, root=ROOT) if code_files else {"nodes": [], "edges": []}

    nodes = list(ast_res["nodes"])
    edges = list(ast_res["edges"])
    hyperedges = []
    seen_ids = {n["id"] for n in nodes}

    def add_node(nid, label, ftype, src, loc=None, url=None, rationale=None):
        if nid in seen_ids:
            return
        seen_ids.add(nid)
        n = {
            "id": nid,
            "label": label,
            "file_type": ftype,
            "source_file": src,
            "source_location": loc,
            "source_url": url,
            "_origin": "semantic",
        }
        if rationale:
            n["rationale"] = rationale
        nodes.append(n)

    def add_edge(src_id, dst_id, rel, conf="EXTRACTED", score=1.0, src_file="reports.md"):
        edges.append({
            "source": src_id,
            "target": dst_id,
            "relation": rel,
            "confidence": conf,
            "confidence_score": score,
            "source_file": src_file,
            "source_location": None,
            "weight": 1.0,
            "_origin": "semantic",
        })

    # Core report & FlashFiber hub nodes
    add_node("reports_literature_review", "SDN Literature Review (61 Papers, 2020-2026)", "document", "reports.md", "L1-L120")
    add_node("ptcl_flashfiber_2026_arch", "PTCL FlashFiber 2026 SDN Architecture", "concept", "reports.md", "L80-L120",
             rationale="Modernizes legacy PTCL 2010 ADSL to GPON/XGS-PON FlashFiber with XAI-SDN and CFR-RL.")

    add_edge("reports_literature_review", "ptcl_flashfiber_2026_arch", "rationale_for", "EXTRACTED", 1.0)

    # Domain hubs + controller hubs + technique hubs
    domain_nodes = defaultdict(list)
    for p in papers:
        dom = p["domain"]
        dom_id = f"domain_{slug(dom)}"
        add_node(dom_id, f"SDN Domain: {dom}", "concept", "reports.md")
        add_edge("reports_literature_review", dom_id, "references", "EXTRACTED", 1.0)

        pid = f"paper_{p['paper_num']:02d}_{slug(p['base_id'])}"
        short_title = p["title"][:72] + ("..." if len(p["title"]) > 72 else "")
        add_node(
            pid,
            f"[P{p['paper_num']:02d} {p['year']}] {short_title}",
            "paper",
            p["local_pdf"],
            f"1-{p.get('num_pages', 1)}p",
            url=p["abs_url"],
        )
        add_edge(pid, dom_id, "references", "EXTRACTED", 1.0, p["local_pdf"])
        domain_nodes[dom_id].append(pid)

        # Link to top controllers
        for ctrl in p.get("controllers", [])[:3]:
            cid = f"ctrl_{slug(ctrl)}"
            add_node(cid, f"Controller: {ctrl}", "concept", "reports.md")
            add_edge(pid, cid, "references", "EXTRACTED", 1.0, p["local_pdf"])

        # Link to top key techniques (curated high-signal subset so graph stays navigable)
        key_techs = {"entropy", "Crossfire", "link flooding", "elephant flow", "QoS", "zero trust",
                     "deep reinforcement learning", "reinforcement learning", "random forest",
                     "bufferbloat", "load balancing", "intent", "sFlow", "micro-segmentation"}
        for tech in p.get("techniques", []):
            if tech in key_techs:
                tid = f"tech_{slug(tech)}"
                add_node(tid, f"Technique: {tech}", "rationale", "reports.md")
                add_edge(pid, tid, "conceptually_related_to", "INFERRED", 0.85, p["local_pdf"])

    # Explicitly connect the 2 selected papers to PTCL FlashFiber architecture & orchestrator
    p1_id = f"paper_02_{slug(papers[1]['base_id'])}"
    p2_id = f"paper_08_{slug(papers[7]['base_id'])}"
    add_edge("ptcl_flashfiber_2026_arch", p1_id, "implements", "EXTRACTED", 1.0, "reports.md")
    add_edge("ptcl_flashfiber_2026_arch", p2_id, "implements", "EXTRACTED", 1.0, "reports.md")
    if "controller_ptcl_sdn_orchestrator_ptclsdnorchestrator" in seen_ids:
        add_edge("controller_ptcl_sdn_orchestrator_ptclsdnorchestrator", "ptcl_flashfiber_2026_arch", "conceptually_related_to", "INFERRED", 0.95, "reports.md")

    hyperedges.append({
        "id": "flashfiber_replicated_papers",
        "label": "Replicated Academic Papers in PTCL FlashFiber SDN",
        "nodes": ["ptcl_flashfiber_2026_arch", p1_id, p2_id],
        "relation": "implement",
        "confidence": "EXTRACTED",
        "confidence_score": 1.0,
        "source_file": "reports.md",
    })

    extraction = {
        "nodes": nodes,
        "edges": edges,
        "hyperedges": hyperedges,
        "input_tokens": 0,
        "output_tokens": 0,
    }

    G = build_from_json(extraction, root=str(ROOT), directed=False)
    communities = cluster(G)
    cohesion = score_all(G, communities)
    gods = god_nodes(G)
    surprises = surprising_connections(G, communities)

    # Auto-label communities meaningfully based on member prefixes
    labels = {}
    for cid, members in communities.items():
        sample_labels = [G.nodes[m].get("label", m) for m in members]
        if any("Domain:" in s for s in sample_labels):
            doms = [s.replace("SDN Domain: ", "") for s in sample_labels if s.startswith("SDN Domain: ")]
            labels[cid] = doms[0] if len(doms) == 1 else f"Research Cluster: {doms[0][:24]}"
        elif any("PTCLSDNOrchestrator" in s for s in sample_labels):
            labels[cid] = "SDN Orchestrator & Mitigations"
        elif any("run_crossfire_attack" in s for s in sample_labels):
            labels[cid] = "Traffic & Attack Simulator"
        elif any("build_presentation" in s for s in sample_labels):
            labels[cid] = "Presentation Generator"
        elif any("NOCRequestHandler" in s for s in sample_labels):
            labels[cid] = "NOC Dashboard Handler"
        elif any("fetch_papers" in s or "analyze_papers" in s for s in sample_labels):
            labels[cid] = "Research Acquisition & Analysis"
        elif any("ptcl_pie_topo" in s for s in sample_labels):
            labels[cid] = "Topology & Runtime Entrypoints"
        else:
            labels[cid] = f"SDN Research & Code Cluster {cid}"

    questions = suggest_questions(G, communities, labels)
    out_dir = Path("graphify-out")
    out_dir.mkdir(exist_ok=True)
    to_json(G, communities, str(out_dir / "graph.json"), community_labels=labels, force=True)
    report_txt = generate(
        G, communities, cohesion, labels, gods, surprises, det,
        {"input": 0, "output": 0}, str(ROOT), suggested_questions=questions
    )
    (out_dir / "GRAPH_REPORT.md").write_text(report_txt, encoding="utf-8")
    (out_dir / ".graphify_labels.json").write_text(json.dumps({str(k): v for k, v in labels.items()}, indent=2), encoding="utf-8")
    to_html(G, communities, str(out_dir / "graph.html"), community_labels=labels)
    print(f"Graphify rebuilt: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, {len(communities)} communities")


def main():
    data = json.loads(EXTRACTED_PATH.read_text(encoding="utf-8"))
    md = build_reports_md(data)
    REPORT_OUT.write_text(md, encoding="utf-8")
    print(f"Wrote {REPORT_OUT} ({len(md):,} chars, {len(data['papers'])} papers)")
    build_connected_graph(data)


if __name__ == "__main__":
    main()
