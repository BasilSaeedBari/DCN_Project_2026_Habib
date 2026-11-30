#!/usr/bin/env python3
"""
Generates the updated 12-slide presentation:
'PTCL FlashFiber (2026) — Modern SDN-Enabled Architecture, 61-Paper Research & Academic Replication'
Saves directly to PTCL_FlashFiber_SDN_Architecture_Presentation.pptx.
Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
"""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Dark-Mode Executive Palette
BG_DARK = RGBColor(7, 13, 31)          # #070D1F Deep Navy
CARD_BG = RGBColor(17, 26, 51)         # #111A33 Slate Card
CARD_BORDER = RGBColor(38, 53, 86)     # #263556
CYAN = RGBColor(56, 189, 248)          # #38BDF8 Sky Cyan
GREEN = RGBColor(16, 185, 129)         # #10B981 PTCL Emerald
RED = RGBColor(239, 68, 68)            # #EF4444 Alert Red
AMBER = RGBColor(245, 158, 11)         # #F59E0B Warning Gold
PURPLE = RGBColor(168, 85, 247)        # #A855F7 Telemetry Purple
WHITE = RGBColor(248, 250, 252)
LIGHT_GRAY = RGBColor(203, 213, 225)
DIM_GRAY = RGBColor(148, 163, 184)


def create_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background()
    return slide


def add_header(slide, title_text, category="DCN FALL 2026 — HABIB UNIVERSITY", slide_num=None):
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(0.32), Inches(11.6), Inches(1.0))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    p0.text = category.upper()
    p0.font.size = Pt(10.5)
    p0.font.bold = True
    p0.font.color.rgb = CYAN

    p1 = tf.add_paragraph()
    p1.text = title_text
    p1.font.size = Pt(23)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    if slide_num is not None:
        nb = slide.shapes.add_textbox(Inches(12.1), Inches(0.35), Inches(0.8), Inches(0.4))
        ntf = nb.text_frame
        np = ntf.paragraphs[0]
        np.text = f"{slide_num:02d}/16"
        np.alignment = PP_ALIGN.RIGHT
        np.font.size = Pt(11)
        np.font.bold = True
        np.font.color.rgb = DIM_GRAY


def add_card(slide, left, top, width, height, title, bullets, border_color=CYAN, title_color=CYAN, font_size=12):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.5)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.22)
    tf.margin_top = Inches(0.16)
    tf.margin_right = Inches(0.22)
    tf.margin_bottom = Inches(0.16)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = title_color
    p0.space_after = Pt(6)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"• {b}"
        p.font.size = Pt(font_size)
        p.font.color.rgb = LIGHT_GRAY
        p.space_after = Pt(4)


def add_metric_box(slide, left, top, width, height, big_num, label, color=GREEN):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = color
    shape.line.width = Pt(1.6)
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p0 = tf.paragraphs[0]
    p0.text = big_num
    p0.alignment = PP_ALIGN.CENTER
    p0.font.size = Pt(28)
    p0.font.bold = True
    p0.font.color.rgb = color

    p1 = tf.add_paragraph()
    p1.text = label
    p1.alignment = PP_ALIGN.CENTER
    p1.font.size = Pt(11.5)
    p1.font.color.rgb = LIGHT_GRAY


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # =========================================================================
    # SLIDE 1: TITLE
    # =========================================================================
    s1 = create_slide(prs)
    tb = s1.shapes.add_textbox(Inches(0.9), Inches(1.4), Inches(11.5), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "DATA COMMUNICATION & NETWORKING (DCN) — FALL 2026 · HABIB UNIVERSITY"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = CYAN
    p0.space_after = Pt(12)

    p1 = tf.add_paragraph()
    p1.text = "PTCL FlashFiber (2026) SDN-Enabled Network"
    p1.font.size = Pt(38)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.text = "Modern FTTH/GPON Re-Architecture, 61-Paper Research & Academic Replication"
    p2.font.size = Pt(21)
    p2.font.bold = True
    p2.font.color.rgb = GREEN
    p2.space_after = Pt(18)

    p3 = tf.add_paragraph()
    p3.text = (
        "Modern FTTH/GPON SDN Architecture  |  Paper 1: XAI-SDN (arXiv:2609.05701)  |  "
        "Paper 2: CFR-RL (arXiv:2004.11986)\n"
        "Live NOC Portal & Deployment: https://dcnp.basilsaeedbari.com"
    )
    p3.font.size = Pt(13.5)
    p3.font.color.rgb = LIGHT_GRAY

    add_metric_box(s1, Inches(0.9), Inches(5.35), Inches(2.6), Inches(1.35), "61 Papers", "2020–2026 SDN Review", CYAN)
    add_metric_box(s1, Inches(3.85), Inches(5.35), Inches(2.6), Inches(1.35), "-87.4%", "Gaming RTT Reduction", GREEN)
    add_metric_box(s1, Inches(6.8), Inches(5.35), Inches(2.6), Inches(1.35), "-99.2%", "Packet Loss Reduction", AMBER)
    add_metric_box(s1, Inches(9.75), Inches(5.35), Inches(2.6), Inches(1.35), "99.6%", "Legitimate Goodput", PURPLE)

    # =========================================================================
    # SLIDE 2: GLOSSARY & NODE NAMING KEY (START HERE!)
    # =========================================================================
    s_gloss = create_slide(prs)
    add_header(s_gloss, "Quick Glossary & Node Naming Key (How to Read Every Slide)", "START HERE — ABBREVIATIONS", 2)
    add_card(
        s_gloss, Inches(0.65), Inches(1.45), Inches(5.85), Inches(5.4),
        "Key Networking & SDN Abbreviations",
        [
            "FTTH / GPON: Fiber-to-the-Home / Gigabit Passive Optical Network (PTCL FlashFiber).",
            "ONT / OLT: Home fiber router (ONT) → Neighborhood PTCL optical splitter cabinet (OLT).",
            "BNG / PIE / GW-SUB: City Broadband Gateway (BNG) → National Optical Core (PIE) → Submarine Cable Gateway (GW-SUB).",
            "OVS / ODL: Open vSwitch (data plane) & OpenDaylight (external SDN controller).",
            "LFA (Crossfire): Link-Flooding Attack choking a shared optical trunk via decoy servers.",
            "RTT / MLU / TCAM: Ping lag (ms) / Max Link Utilization / Switch rule memory.",
            "XAI / SHAP / CFR-RL: Explainable AI (Paper 1) & RL Critical Flow Rerouting (Paper 2)."
        ], CYAN, CYAN, font_size=11.5
    )
    add_card(
        s_gloss, Inches(6.8), Inches(1.45), Inches(5.85), Inches(5.4),
        "Node Naming Key (100% Consistent Across Mininet, sFlow-RT & UI)",
        [
            "s1–s7 = OpenFlow Switches (s1 KHI-OLT, s2 LHR-OLT, s3 KHI-BNG, s4 LHR-BNG, s5 PIE-KHI, s6 PIE-LHR, s7 GW-SUB).",
            "h_ = Host; _k = Karachi, _l = Lahore, _s = Server.",
            "h_gamer_k & h_voip_l: Honest low-latency gamer & VoIP/video caller ('Mice' flows).",
            "h_4k_k, h_4k_l, h_cloud_k: Honest heavy 4K streaming & cloud backup users ('Elephant' flows).",
            "h_bot_k1, h_bot_k2, h_bot_l1: Malware-infected ('Bot' / zombie) home fiber routers launching attacks!",
            "h_game_s / h_cdn_p,a / h_decoy: Game server, 4K CDN mirrors, & Crossfire decoy website."
        ], GREEN, GREEN, font_size=11.5
    )

    # =========================================================================
    # SLIDE 3: WHY WE MODERNIZED (2010 ADSL -> 2026 FLASHFIBER)
    # =========================================================================
    s2 = create_slide(prs)
    add_header(s2, "Why Fast PTCL FlashFiber (2026) Still Fails Without SDN", "PROBLEM REFRAMING", 3)
    add_card(
        s2, Inches(0.65), Inches(1.45), Inches(5.8), Inches(2.6),
        "1. Shared GPON Upstream Bottleneck (1:32 / 1:64 Split)",
        [
            "FlashFiber offers 50M–1 Gbps per home, but GPON shares only 1.244 Gbps upstream across 32–64 ONTs.",
            "Just 1–2 compromised 1 Gbps ONTs flooding upstream immediately saturate the OLT splitter.",
            "Neighbors on the same fiber PON suffer >400 ms latency and >50% packet loss."
        ], RED, RED
    )
    add_card(
        s2, Inches(6.85), Inches(1.45), Inches(5.8), Inches(2.6),
        "2. Amplified Crossfire / Carpet-Bombing LFA",
        [
            "In 2010, a 2 Mbps ADSL bot barely dented a core link. In 2026, fiber bots are 100× stronger.",
            "Coordinated ONTs flood decoy servers to choke PIE optical trunks & Submarine Gateways (SEA-ME-WE/PEACE).",
            "Game/cloud servers see no direct attack while users nationwide disconnect."
        ], AMBER, AMBER
    )
    add_card(
        s2, Inches(0.65), Inches(4.3), Inches(5.8), Inches(2.6),
        "3. BNG & Peering Microbursts (Bufferbloat)",
        [
            "1 Gbps residential elephant flows (4K/8K streaming, cloud backups) converge on shared Metro BNG queues.",
            "Unmanaged FIFO queues induce severe tail-latency spikes on interactive gaming/VoIP mice flows.",
            "Nominal speed rises, yet real-time SLA (<35 ms) collapses during peak bursts."
        ], CYAN, CYAN
    )
    add_card(
        s2, Inches(6.85), Inches(4.3), Inches(5.8), Inches(2.6),
        "4. Compromised ONT / East-West Lateral Threats",
        [
            "Without zero-trust ingress filtering at the OLT/BNG edge, compromised CPEs flood peer subscribers.",
            "Static OSPF/ECMP routing cannot distinguish malicious floods from legitimate 4K streams.",
            "Conclusion: Faster fiber makes intelligent, explainable SDN MORE critical than in 2010."
        ], PURPLE, PURPLE
    )

    # =========================================================================
    # SLIDE 3: 61-PAPER LITERATURE REVIEW & GRAPHIFY
    # =========================================================================
    s3 = create_slide(prs)
    add_header(s3, "61-Paper SDN Literature Review (2020–2026) & Knowledge Graph", "RESEARCH FOUNDATION", 4)
    add_card(
        s3, Inches(0.65), Inches(1.45), Inches(6.0), Inches(5.4),
        "Systematic Corpus Across 9 SDN Domains (reports.md)",
        [
            "Downloaded & analyzed 61 open-access 2020–2026 arXiv papers via reproducible scripts/fetch_papers.py.",
            "9 Domains: DDoS Protection (7), Traffic Engineering (7), QoS (7), Load Balancing (6), Monitoring/Telemetry (7), Anomaly Detection (7), Bandwidth Management (7), Access Control (6), Intent-Based Networking (7).",
            "Dominant Controllers: OpenDaylight, ONOS, Ryu, POX, Floodlight; Data Plane: Mininet + OVS + OpenFlow 1.3.",
            "Finding #1: Static rate thresholds fail on high-speed SDN; rolling entropy + explainable ML (XAI) is state of the art.",
            "Finding #2: Rerouting all flows exhausts TCAM; RL selective elephant rerouting (10–21% traffic) minimizes MLU."
        ], CYAN, CYAN
    )
    add_card(
        s3, Inches(6.95), Inches(1.45), Inches(5.7), Inches(2.5),
        "Graphify Knowledge Graph (graphify-out/graph.html)",
        [
            "333 Nodes · 646 Edges · 21 Communities linking all 61 papers, 9 domains, controllers, techniques & codebase AST.",
            "Enables structural querying across research findings and Python implementation modules."
        ], PURPLE, PURPLE
    )
    add_card(
        s3, Inches(6.95), Inches(4.2), Inches(5.7), Inches(2.65),
        "Two Papers Selected for Direct Replication",
        [
            "Paper 1 (Security): XAI-SDN (Ahmad et al., 2026, arXiv:2609.05701) — O(1) 8-Metric Shannon Entropy + RF + SHAP.",
            "Paper 2 (Traffic Engineering): CFR-RL (Zhang et al., 2020, arXiv:2004.11986) — RL Critical Flow Rerouting for Min-MLU.",
            "Together they cover both edge security and optical core congestion."
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 4: FLASHFIBER TOPOLOGY (7-SWITCH OPENFLOW 1.3)
    # =========================================================================
    s4 = create_slide(prs)
    add_header(s4, "Modern PTCL FlashFiber (2026) 7-Switch OpenFlow 1.3 Topology", "DATA PLANE ARCHITECTURE", 5)
    add_card(
        s4, Inches(0.65), Inches(1.45), Inches(3.8), Inches(5.4),
        "Access & GPON OLT Layer",
        [
            "Karachi ONTs (10.10.0.0/24): h_gamer_k, h_4k_k, h_cloud_k, h_bot_k1 (1G), h_bot_k2.",
            "Lahore ONTs (10.20.0.0/24): h_voip_l, h_4k_l, h_bot_l1.",
            "s1 (KHI-OLT) & s2 (LHR-OLT): Model 1.244 Gbps shared GPON upstream (125M scaled 1:10).",
            "Paper 1 (XAI-SDN) enforces surgical Table 1 DROP/METER right at the OLT edge."
        ], AMBER, AMBER
    )
    add_card(
        s4, Inches(4.75), Inches(1.45), Inches(3.8), Inches(5.4),
        "Metro BNG & PIE Optical Core",
        [
            "s3 (KHI-BNG) & s4 (LHR-BNG): Metro PE aggregation with OpenFlow 1.3 Tables 0–3.",
            "s5 (PIE-KHI) & s6 (PIE-LHR): Inter-city 30G optical trunk (14 ms).",
            "Primary Trunk (s5 → s7): 20G, 4 ms — Critical Crossfire LFA target.",
            "Backup Trunk (s6 → s7): 20G, 16 ms — Paper 2 (CFR-RL) elephant reroute path."
        ], CYAN, CYAN
    )
    add_card(
        s4, Inches(8.85), Inches(1.45), Inches(3.8), Inches(5.4),
        "Submarine & CDN Gateway",
        [
            "s7 (GW-SUB, 10.30.0.0/24): Models SEA-ME-WE / PEACE / TW1 international & local CDN gateway.",
            "h_game_s (.10): Competitive UDP 27015 game server.",
            "h_cdn_p (.20) & h_cdn_a (.21): 4K/8K streaming & cloud mirrors.",
            "h_decoy (.30): Crossfire LFA decoy subnet.",
            "Companion Packet Tracer file: topology/dcnproject.pkt."
        ], PURPLE, PURPLE
    )

    # =========================================================================
    # SLIDE 5: 6-STAGE PIPELINE & MULTI-TABLE OPENFLOW
    # =========================================================================
    s5 = create_slide(prs)
    add_header(s5, "Closed-Loop 6-Stage SDN Pipeline & Multi-Table OpenFlow 1.3", "SYSTEM PIPELINE", 6)
    add_card(
        s5, Inches(0.65), Inches(1.45), Inches(12.0), Inches(1.45),
        "End-to-End Expected Outcome Pipeline",
        [
            "Mininet Topology (ptcl_flashfiber_topo.py)  →  OpenFlow 1.3 Switches (OVS s1–s7)  →  External SDN Controller (OpenDaylight RESTCONF)",
            "→  SDN Application / Monitoring Logic (sFlow-RT + XAI-SDN + CFR-RL)  →  Network Control Action (DROP / METER / REROUTE)  →  Performance Evaluation"
        ], GREEN, GREEN, font_size=12.5
    )
    add_card(s5, Inches(0.65), Inches(3.2), Inches(2.8), Inches(3.6), "Table 0: Hygiene", [
        "Ingress packet validation.",
        "Drops oversized ICMP (Ping of Death) & bogons.",
        "Passes clean traffic via goto_table:1."
    ], CYAN, CYAN)
    add_card(s5, Inches(3.72), Inches(3.2), Inches(2.8), Inches(3.6), "Table 1: XAI-SDN", [
        "Enforces Paper 1 security decisions.",
        "DROP high-confidence GPON/DDoS floods.",
        "METER suspicious bursts; clean → goto_table:2."
    ], RED, RED)
    add_card(s5, Inches(6.79), Inches(3.2), Inches(2.8), Inches(3.6), "Table 2: CFR-RL", [
        "Enforces Paper 2 traffic engineering.",
        "Steers top-K critical elephant flows to backup PIE trunk.",
        "Mice flows bypass → goto_table:3."
    ], AMBER, AMBER)
    add_card(s5, Inches(9.86), Inches(3.2), Inches(2.8), Inches(3.6), "Table 3: ECMP/QoS", [
        "Default shortest-path forwarding.",
        "Preserves lowest-latency primary optical path for gaming & VoIP mice flows."
    ], GREEN, GREEN)

    # =========================================================================
    # SLIDE 6: PAPER 1 REPLICATION (XAI-SDN)
    # =========================================================================
    s6 = create_slide(prs)
    add_header(s6, "Paper 1 Replication: XAI-SDN (Ahmad et al., 7)", "ACADEMIC IMPLEMENTATION #1", 7)
    add_card(
        s6, Inches(0.65), Inches(1.45), Inches(6.0), Inches(5.4),
        "Provenance & Algorithm (arXiv:2609.05701)",
        [
            "Source: Adeel Ahmad et al. (2026), 'XAI-SDN: An Explainable Entropy-Guided ML Framework for Real-Time DDoS Detection in SDN'.",
            "Module: controller/papers/paper1_xai_sdn.py.",
            "O(1) Rolling 8-Metric Shannon Entropy: tracks src_ip, dst_ip, src_port, dst_port, protocol, pkt_size, iat_bucket, flow_flags incrementally per packet window.",
            "Explainable Random Forest Classifier: classifies BENIGN, GPON_UPSTREAM_FLOOD, or CROSSFIRE_LFA with sub-ms inference.",
            "SHAP-Style Tree Path Attribution: outputs exact per-feature contributions explaining every DROP/METER action."
        ], AMBER, AMBER
    )
    add_card(
        s6, Inches(6.95), Inches(1.45), Inches(5.7), Inches(5.4),
        "How It Protects PTCL FlashFiber",
        [
            "Distinguishes legitimate 1 Gbps 4K streaming (high port/size diversity) from compromised ONT floods (collapsed entropy + high UDP pps).",
            "Quarantines malicious ONTs right at GPON OLT s1/s2 before they can saturate the shared 1.244 Gbps upstream.",
            "Zero collateral damage: 0 false positives across the 60s stress test (F1 = 1.0000).",
            "NOC operators see transparent logs: e.g., 'DROP 10.10.0.91 driven by H_dst_port=-0.38, pps=+0.34'."
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 7: PAPER 2 REPLICATION (CFR-RL)
    # =========================================================================
    s7 = create_slide(prs)
    add_header(s7, "Paper 2 Replication: CFR-RL (Zhang et al., 8)", "ACADEMIC IMPLEMENTATION #2", 8)
    add_card(
        s7, Inches(0.65), Inches(1.45), Inches(6.0), Inches(5.4),
        "Provenance & Algorithm (arXiv:2004.11986 / IEEE JSAC)",
        [
            "Source: Junjie Zhang, Minghao Ye, Zehua Guo et al. (2020), 'CFR-RL: Traffic Engineering with Reinforcement Learning in SDN'.",
            "Module: controller/papers/paper2_cfr_rl.py.",
            "Selective Critical Flow Rerouting: leaves 75–90% of flows on default ECMP and reroutes only Top-K Critical Elephant Flows.",
            "Online REINFORCE Policy Gradient: scores flows by [bitrate, congestion_exposure, is_elephant, mice_guard] and updates weights to minimize MLU.",
            "Min-Max Link Utilization (MLU) Optimizer: balances PIE-KHI primary (20G) and PIE-LHR backup (20G) trunks."
        ], CYAN, CYAN
    )
    add_card(
        s7, Inches(6.95), Inches(1.45), Inches(5.7), Inches(5.4),
        "How It Optimizes PTCL FlashFiber",
        [
            "Prevents OpenFlow TCAM table exhaustion: averages only 2.42 active rules per telemetry window.",
            "Eliminates TCP packet reordering for interactive flows by never rerouting gaming/VoIP mice.",
            "Defeats peak-hour 4K/8K elephant microbursts and residual Crossfire link load on the Karachi Submarine trunk.",
            "Cuts combined mean gaming RTT down to 55.94 ms (vs 63.88 ms with XAI-SDN alone, and 444.88 ms unprotected)."
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 8: 4-ACT SIMULATION METHODOLOGY
    # =========================================================================
    s8 = create_slide(prs)
    add_header(s8, "60-Second 4-Act FlashFiber Evaluation Methodology", "EXPERIMENTAL DESIGN", 9)
    add_card(s8, Inches(0.65), Inches(1.5), Inches(2.8), Inches(4.8), "Act 0 (t=0–14s)\nNormal Peak", [
        "Gaming mice (1.8 Mbps), VoIP (1.2 Mbps), 4K streaming (38 Mbps), Cloud backup (34 Mbps).",
        "Clean optical RTT ~14–20 ms, 0% loss."
    ], GREEN, GREEN)
    add_card(s8, Inches(3.72), Inches(1.5), Inches(2.8), Inches(4.8), "Act 1 (t=15–29s)\nGPON Flood", [
        "Compromised 1G ONT (10.10.0.91) floods UDP 27015 at 96 Mbps (960M real).",
        "Overloads 125M (1.244G) shared OLT uplink."
    ], RED, RED)
    add_card(s8, Inches(6.79), Inches(1.5), Inches(2.8), Inches(4.8), "Act 2 (t=30–44s)\nCrossfire + 8K", [
        "Multi-ONT Crossfire bots target decoy 10.30.0.30 + 44 Mbps 8K elephant burst.",
        "Saturates primary PIE-KHI ↔ GW-SUB trunk."
    ], AMBER, AMBER)
    add_card(s8, Inches(9.86), Inches(1.5), Inches(2.8), Inches(4.8), "Act 3 (t=45–59s)\nCompound Stress", [
        "Simultaneous GPON Flood + Crossfire LFA + Peak 4K/8K elephants.",
        "Tests combined XAI-SDN + CFR-RL resilience."
    ], PURPLE, PURPLE)

    # =========================================================================
    # SLIDE 9: WHAT WE ARE REALLY MEASURING (METRICS & WHY THEY MATTER)
    # =========================================================================
    s9m = create_slide(prs)
    add_header(s9m, "What Are We Really Measuring? (Evaluation Metrics Explained)", "MEASUREMENT FRAMEWORK", 10)
    add_card(
        s9m, Inches(0.65), Inches(1.45), Inches(3.8), Inches(2.55),
        "1. Gaming / VoIP RTT (Mean & p95)",
        [
            "Round-Trip Time (ms) for latency-sensitive mice flows (h_gamer_k → h_game_s).",
            "Healthy FlashFiber SLA: <35 ms. Above 150 ms = lag; >400 ms = unplayable.",
            "p95 captures tail-latency bufferbloat spikes."
        ], CYAN, CYAN
    )
    add_card(
        s9m, Inches(4.75), Inches(1.45), Inches(3.8), Inches(2.55),
        "2. Packet Loss (%) & Goodput (%)",
        [
            "Packet Loss: % of frames dropped when GPON/PIE queues overflow.",
            "Benign Goodput: % of HONEST subscriber traffic successfully delivered.",
            "Proves protection doesn't drop innocent 4K/gaming users."
        ], GREEN, GREEN
    )
    add_card(
        s9m, Inches(8.85), Inches(1.45), Inches(3.8), Inches(2.55),
        "3. Maximum Link Utilization (MLU)",
        [
            "MLU = Load / Capacity of the single busiest link in the network.",
            "MLU < 0.70 = healthy; MLU > 1.00 = severe queue saturation.",
            "Primary optimization target of Paper 2 (CFR-RL)."
        ], AMBER, AMBER
    )
    add_card(
        s9m, Inches(0.65), Inches(4.3), Inches(5.85), Inches(2.55),
        "4. Detection Accuracy (F1 Score & False Positives)",
        [
            "Measures whether Paper 1 (XAI-SDN) accurately flags GPON Flood & Crossfire bots without misclassifying legitimate 1 Gbps 4K streams.",
            "Target: F1 = 1.0000 with 0 False Positives + human-readable SHAP attributions."
        ], PURPLE, PURPLE
    )
    add_card(
        s9m, Inches(6.8), Inches(4.3), Inches(5.85), Inches(2.55),
        "5. OpenFlow TCAM Rule Count (Control-Plane Overhead)",
        [
            "Hardware switches have limited TCAM rule memory.",
            "Paper 2 (CFR-RL) reroutes ONLY Top-K critical elephant flows (~2.42 active rules/window) instead of flooding switches with hundreds of rules."
        ], RED, RED
    )

    # =========================================================================
    # SLIDE 10: LIVE DEMO VISUAL GUIDE — ACT 1 & ACT 2 (WHAT LIGHTS UP)
    # =========================================================================
    s10v = create_slide(prs)
    add_header(s10v, "Live Demo Visual Guide: Act 1 & Act 2 (Where to Look)", "TOPOLOGY WALKTHROUGH", 11)
    add_card(
        s10v, Inches(0.65), Inches(1.45), Inches(5.85), Inches(5.4),
        "Act 1: Normal FlashFiber Baseline",
        [
            "Source: h_gamer_k (10.10.0.10) + h_4k_k (10.10.0.11) + h_cloud_k (10.10.0.12).",
            "Destination: h_game_s (10.30.0.10:27015) & h_cdn_p (10.30.0.20:443).",
            "Path to Watch: KHI ONTs → s1 (KHI-OLT) → s3 (KHI-BNG) → s5 (PIE-KHI) → s7 (GW-SUB).",
            "What Lights Up: Calm BLUE/CYAN links (~25% load). RTT ~18 ms, Loss 0.0%.",
            "In Mininet CLI: `h_gamer_k ping -c 4 10.30.0.10` returns live ~12–16 ms replies."
        ], CYAN, CYAN
    )
    add_card(
        s10v, Inches(6.8), Inches(1.45), Inches(5.85), Inches(5.4),
        "Act 2: Compromised 1G ONT GPON Upstream Flood",
        [
            "Attack Source: h_bot_k1 (10.10.0.91) blasting 95 Mbps UDP 27015.",
            "Attack Destination: h_game_s (10.30.0.10:27015).",
            "Bottleneck Link to Watch: s1 (KHI-OLT) → s3 (KHI-BNG) (1.244G shared GPON up).",
            "UNPROTECTED (Lights Up RED): s1→s3 glows BRIGHT RED (98%), RTT jumps to ~385 ms, Loss 42.5%, sFlow-RT Top Ports spikes!",
            "PROTECTED (XAI-SDN): Drops 10.10.0.91 at s1 Table 1 → links turn EMERALD GREEN (38%), RTT recovers to ~46 ms, SHAP prints pps & H_dst_port."
        ], RED, RED
    )

    # =========================================================================
    # SLIDE 11: LIVE DEMO VISUAL GUIDE — ACT 3 & ACT 4 (WHAT LIGHTS UP)
    # =========================================================================
    s11v = create_slide(prs)
    add_header(s11v, "Live Demo Visual Guide: Act 3 & Act 4 (Where to Look)", "TOPOLOGY WALKTHROUGH", 12)
    add_card(
        s11v, Inches(0.65), Inches(1.45), Inches(5.85), Inches(5.4),
        "Act 3: Targeted East-West Subscriber Choke",
        [
            "Attack Source: h_bot_k1 (10.10.0.91, Karachi ONT).",
            "Victim Destination: h_voip_l (10.20.0.10, Lahore VoIP/Telehealth ONT).",
            "Path to Watch: s1 → s3 (KHI-BNG) → s5 (PIE-KHI) ↔ s6 (PIE-LHR) → s4 → s2.",
            "UNPROTECTED (Lights Up RED): s1→s3→s5→s6 glow BRIGHT RED (95%), choking Lahore victim's VoIP session (RTT ~340 ms, Loss 36%).",
            "PROTECTED (XAI-SDN Ingress Shield): Table 1 DROP on Metro BNG s3 blocks lateral flood at source → links return to EMERALD GREEN (~42 ms)."
        ], AMBER, AMBER
    )
    add_card(
        s11v, Inches(6.8), Inches(1.45), Inches(5.85), Inches(5.4),
        "Act 4: Indirect Crossfire LFA & CFR-RL Rerouting",
        [
            "Attack Sources: h_bot_k2 (10.10.0.92) + h_bot_l1 (10.20.0.91).",
            "Decoy Destination: h_decoy (10.30.0.30:8080) — NOT the game server!",
            "Bottleneck to Watch: s5 (PIE-KHI) → s7 (GW-SUB) (Primary 20G Submarine Trunk).",
            "UNPROTECTED (Lights Up RED): s5→s7 glows BRIGHT RED (99%), Gaming RTT hits 445 ms, Loss 51.6% even though h_game_s sees zero attack.",
            "PROTECTED (CFR-RL): Reroutes Top-K 4K elephants (h_4k_k) onto s5 → s6 (PIE-LHR) → s7 (lights up EMERALD GREEN 58%), freeing primary trunk for gaming (~56 ms)!"
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 12: BEFORE VS AFTER QUANTITATIVE RESULTS
    # =========================================================================
    s9 = create_slide(prs)
    add_header(s9, "Quantitative Before vs. After Results (Attack & Congestion Acts)", "PERFORMANCE EVALUATION", 13)

    # Native PowerPoint Table
    rows, cols = 5, 7
    tbl_shape = s9.shapes.add_table(rows, cols, Inches(0.65), Inches(1.45), Inches(12.0), Inches(3.3))
    tbl = tbl_shape.table
    headers = ["Configuration", "Mean RTT", "p95 RTT", "Pkt Loss", "Peak MLU", "Goodput", "F1 / Rules"]
    data_rows = [
        ["1. Unprotected FlashFiber (Baseline)", "444.88 ms", "620.82 ms", "51.57%", "2.20", "48.4%", "0.00 / 0.0"],
        ["2. Paper 1 Only (XAI-SDN)", "63.88 ms", "105.14 ms", "0.39%", "0.93", "99.6%", "1.00 / 2.0"],
        ["3. Paper 2 Only (CFR-RL)", "302.44 ms", "525.21 ms", "40.82%", "2.20", "59.2%", "0.00 / 1.9"],
        ["4. Combined XAI-SDN + CFR-RL", "55.94 ms", "92.06 ms", "0.39%", "0.93", "99.6%", "1.00 / 2.4"],
    ]
    for c, h in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(23, 37, 84)
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = CYAN
    for r_idx, row in enumerate(data_rows, 1):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(16, 42, 42) if r_idx == 4 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(12)
            p.font.bold = (r_idx == 4)
            p.font.color.rgb = GREEN if r_idx == 4 else (RED if r_idx == 1 and c_idx in (1, 3, 4) else LIGHT_GRAY)

    add_card(
        s9, Inches(0.65), Inches(5.05), Inches(12.0), Inches(1.9),
        "Key Evaluation Takeaways (evaluation/EVALUATION_REPORT.md)",
        [
            "Combined XAI-SDN + CFR-RL cuts Mean Gaming RTT by 87.4%, p95 tail latency by 85.2%, Packet Loss by 99.2%, and Peak MLU by 57.7%.",
            "Neither paper alone is sufficient: XAI-SDN stops malicious floods; CFR-RL steers legitimate 4K/8K elephants off congested optical trunks."
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 10: EXPLAINABLE AI (XAI) & TELEMETRY ANALYTICS
    # =========================================================================
    s10 = create_slide(prs)
    add_header(s10, "Explainable Security & Deep Analytics for ISP NOC Operators", "OBSERVABILITY & XAI", 14)
    add_card(
        s10, Inches(0.65), Inches(1.45), Inches(6.2), Inches(5.4),
        "Sample Live XAI-SDN Attribution Audit Output",
        [
            "Timestamp t=15s | Source: 10.10.0.91 (Compromised 1G ONT) | Action: Table 1 DROP",
            "Predicted Class: GPON_UPSTREAM_FLOOD (Confidence: 1.00)",
            "Top SHAP Feature Attributions: pps (+0.34), H_dst_port (-0.28), bitrate_mbps (+0.22), H_pkt_size (-0.16).",
            "Why This Matters: Operators never trust black-box auto-blocking on live residential fiber — XAI-SDN provides full auditability."
        ], AMBER, AMBER
    )
    add_card(
        s10, Inches(7.15), Inches(1.45), Inches(5.5), Inches(5.4),
        "Deep Analytical Visibility Added",
        [
            "Per-second link utilization across GPON OLT, PIE Primary, and PIE Backup trunks.",
            "Steady ~24% baseline residential load + ~14 KB/s sFlow v5 & STP overhead at idle (>140 KB in ~10s); SDN triggers only when entropy collapses or MLU > 70%.",
            "CFR-RL online REINFORCE policy weight convergence & reward history.",
            "Exportable JSON/CSV datasets + dark-mode SVG charts in evaluation/."
        ], CYAN, CYAN
    )

    # =========================================================================
    # SLIDE 11: SOFTWARE ENGINEERING & PROJECT MANAGEMENT
    # =========================================================================
    s11 = create_slide(prs)
    add_header(s11, "Software Engineering Notations & Phased Project Management", "SE / PM DISCIPLINE", 15)
    add_card(
        s11, Inches(0.65), Inches(1.45), Inches(5.8), Inches(5.4),
        "Formal SE Documentation (docs/)",
        [
            "docs/SRS.md: IEEE 830 / ISO 29148 Functional (FR-01..07) & Non-Functional (NFR-01..05) requirements.",
            "docs/ARCHITECTURE.md: UML 2.5 Component, Deployment, Class, Sequence & OpenFlow State Machine diagrams.",
            "docs/ADRs.md: 4 Architecture Decision Records documenting FlashFiber pivot & paper choices.",
            "docs/COMPLETE_BEGINNER_GUIDE.md: Zero-prerequisite guide with real-life metaphors for any presenter."
        ], CYAN, CYAN
    )
    add_card(
        s11, Inches(6.85), Inches(1.45), Inches(5.8), Inches(5.4),
        "Phased Handoff & Version Control (HANDOFF.md)",
        [
            "Phase 1: Handoff tracker + 61 papers downloaded (9bdfb69).",
            "Phase 2: PDF analysis + reports.md + graphify (17c3d3d).",
            "Phase 3: FlashFiber re-architecture & UML/SRS/ADRs (61e383f).",
            "Phase 4: FlashFiber Mininet topology & traffic (f469b18).",
            "Phase 5: XAI-SDN & CFR-RL replication + evaluation (c74164f).",
            "Phase 6: Topology SVG + Portainer Docker Compose (d05e0ab)."
        ], GREEN, GREEN
    )

    # =========================================================================
    # SLIDE 12: PORTAINER DEPLOYMENT & LIVE DEMO
    # =========================================================================
    s12 = create_slide(prs)
    add_header(s12, "One-Click Portainer Deployment & Live Demonstration", "LIVE DEMO READY", 16)
    add_card(
        s12, Inches(0.65), Inches(1.45), Inches(6.0), Inches(5.4),
        "Docker Compose / Portainer Stack (dcnp.basilsaeedbari.com)",
        [
            "Deploy directly from GitHub via Portainer Stacks using docker-compose.yml.",
            "Caddy Docker Proxy on proxy-net serves https://dcnp.basilsaeedbari.com automatically.",
            "4 Containers: ptcl_noc_portal (:5000), ptcl_vm1_controller (XAI-SDN + CFR-RL), ptcl_vm1_sflow_rt, ptcl_vm2_mininet (privileged OVS/Mininet).",
            "Optional --profile odl spins up full OpenDaylight Karaf."
        ], CYAN, CYAN
    )
    add_card(
        s12, Inches(6.95), Inches(1.45), Inches(5.7), Inches(5.4),
        "Live Presentation Walkthrough & Dual Compatibility",
        [
            "Tab 1 (Live Command Center): Animated glowing topology, live 1s charts, 1-click Unprotected & Protected 4-Act sequencers, and embedded real Mininet PTY CLI (pingall, dump-flows).",
            "Tab 2 (60s Evaluation): Before/After table, SHAP attribution logs & from-scratch Academic Provenance Disclosure.",
            "Tab 3 (sFlow-RT Telemetry): Live 19-node/19-link mininet-dashboard topology, Top Flows & Top Ports.",
            "Top Links: Interactive 333-node Graphify Explorer (/graph) & 61-Paper Report (/reports). 100% compatible with manual 2-VM setup."
        ], GREEN, GREEN
    )

    out_path = Path("PTCL_FlashFiber_SDN_Architecture_Presentation.pptx")
    prs.save(str(out_path))
    print(f"Saved updated 16-slide presentation to {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_presentation()
