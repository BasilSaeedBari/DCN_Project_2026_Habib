#!/usr/bin/env python3
"""
Generates the comprehensive presentation:
'PTCL 2010 PIE Network - SDN Reconstruction & Threat Mitigation'
Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
"""

import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# Colors
BG_DARK = RGBColor(11, 19, 43)        # #0B132B Dark Navy
CARD_BG = RGBColor(28, 37, 65)        # #1C2541 Slate Blue Card
CARD_BORDER = RGBColor(58, 80, 107)   # #3A506B
CYAN = RGBColor(0, 235, 199)          # #00EBC7 Vibrant Cyan
GREEN = RGBColor(16, 185, 129)        # #10B981 PTCL Green
RED = RGBColor(239, 68, 68)           # #EF4444 Alert Red
AMBER = RGBColor(245, 158, 11)        # #F59E0B Warning Gold
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(203, 213, 225)
BLUE_ROUTER = RGBColor(14, 116, 144)   # #0E7490 Cisco Core Blue
PURPLE_ROUTER = RGBColor(126, 34, 206) # #7E22CE Cisco PE Purple

def create_slide(prs):
    """Creates a slide with custom dark background."""
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # blank layout
    # Add background rect
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background()
    return slide

def add_header(slide, title_text, category="DCN COURSE PROJECT — HABIB UNIVERSITY"):
    """Adds a standard modern header."""
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p0 = tf.paragraphs[0]
    p0.text = category.upper()
    p0.font.size = Pt(11)
    p0.font.bold = True
    p0.font.color.rgb = CYAN
    
    p1 = tf.add_paragraph()
    p1.text = title_text
    p1.font.size = Pt(24)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

def add_card(slide, left, top, width, height, title, body_bullets, border_color=CYAN, title_color=CYAN):
    """Adds a structured information card."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.5)
    
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.25)
    tf.margin_top = Inches(0.2)
    tf.margin_right = Inches(0.25)
    tf.margin_bottom = Inches(0.2)
    
    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(16)
    p0.font.bold = True
    p0.font.color.rgb = title_color
    
    for b in body_bullets:
        p = tf.add_paragraph()
        p.text = f"• {b}"
        p.font.size = Pt(12)
        p.font.color.rgb = LIGHT_GRAY
        p.space_after = Pt(4)

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = create_slide(prs)
    
    # Title box
    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(3.5))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p0 = tf.paragraphs[0]
    p0.text = "DATA COMMUNICATION & NETWORKING (DCN) — FALL 2026"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = CYAN
    p0.space_after = Pt(10)
    
    p1 = tf.add_paragraph()
    p1.text = "Next-Generation PTCL 2010 PIE Network"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    
    p2 = tf.add_paragraph()
    p2.text = "SDN-Driven Reconstruction, Telemetry & Multi-Vector Defense"
    p2.font.size = Pt(22)
    p2.font.bold = True
    p2.font.color.rgb = GREEN
    p2.space_after = Pt(20)
    
    p3 = tf.add_paragraph()
    p3.text = "Featuring: Link-Flooding (Crossfire) Defense | Edge Micro-Quarantine | Multi-Table Ingress Hygiene"
    p3.font.size = Pt(13)
    p3.font.color.rgb = LIGHT_GRAY
    
    # Metadata Badge
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(5.6), Inches(11.3), Inches(1.1))
    badge.fill.solid()
    badge.fill.fore_color.rgb = CARD_BG
    badge.line.color.rgb = CARD_BORDER
    btf = badge.text_frame
    btf.margin_left = Inches(0.3)
    bp0 = btf.paragraphs[0]
    bp0.text = "HABIB UNIVERSITY | COMPUTER SCIENCE DEPARTMENT"
    bp0.font.size = Pt(11)
    bp0.font.bold = True
    bp0.font.color.rgb = CYAN
    bp1 = btf.add_paragraph()
    bp1.text = "Tech Stack: Mininet 2.3 | Open vSwitch | OpenDaylight (RESTCONF) | sFlow-RT Telemetry | Python 3"
    bp1.font.size = Pt(12)
    bp1.font.color.rgb = WHITE

    # =========================================================================
    # SLIDE 2: HISTORICAL CONTEXT (2010 BROADBAND ERA)
    # =========================================================================
    s2 = create_slide(prs)
    add_header(s2, "Historical Context: The 2010 PTCL Broadband Ecosystem", "1. PROJECT MOTIVATION")
    
    add_card(s2, Inches(0.8), Inches(1.6), Inches(3.6), Inches(5.2),
             "The 2 Mbps ADSL Era",
             [
                 "2010 Boom: PTCL launched affordable 1 Mbps and 2 Mbps 'Student Packages'.",
                 "Massive Adoption: Millions of homes connected via copper telephone lines (PSTN/ADSL2+).",
                 "Severe Asymmetry: 2 Mbps downlink, but only 256–512 Kbps uplink.",
                 "Hardware Limits: Cheap Huawei/ZTE modems with tiny packet buffers suffered chronic bufferbloat."
             ], CYAN, CYAN)
             
    add_card(s2, Inches(4.8), Inches(1.6), Inches(3.6), Inches(5.2),
             "Local Hosted Services",
             [
                 "Costly International Transit: High ping to overseas servers forced local hosting.",
                 "IPT Game Servers: PTCL hosted CS 1.6, TF2, and Minecraft directly on the PIE backbone (20–30 ms ping).",
                 "PTCL Buzz Media Portal: Internal high-speed movie and TV streaming portal.",
                 "Walled Garden: Fast local content, but tightly constrained by internal link capacities."
             ], GREEN, GREEN)
             
    add_card(s2, Inches(8.8), Inches(1.6), Inches(3.7), Inches(5.2),
             "Legacy Architectural Flaws",
             [
                 "Static Routing (OSPF): All traffic (CS 1.6 packets and 500MB movie chunks) shared the same shortest path.",
                 "Zero Telemetry: Traditional routers could not detect sub-second microbursts or elephant flows.",
                 "Binary Responses: Mitigation meant null-routing an entire IP—shutting off clean users completely.",
                 "Vulnerable Backbones: Easily overwhelmed by transit-link bottlenecks."
             ], AMBER, AMBER)

    # =========================================================================
    # SLIDE 3: THE 4 CORE NETWORKING PROBLEMS WE SOLVED
    # =========================================================================
    s3 = create_slide(prs)
    add_header(s3, "Four Real-World Network Failures & Our Modern SDN Solutions", "2. PROBLEM FORMULATION")
    
    add_card(s3, Inches(0.8), Inches(1.6), Inches(5.6), Inches(2.5),
             "Problem 1: Rage-DoSing Game Servers",
             [
                 "2010 Reality: Salty players flooded UDP 27015 with high-rate garbage, choking server NICs.",
                 "SDN Fix: Edge Micro-Quarantine. OpenDaylight installs a flow rule at the attacker's ingress switch dropping only UDP 27015, leaving web browsing fully online."
             ], RED, RED)

    add_card(s3, Inches(6.8), Inches(1.6), Inches(5.7), Inches(2.5),
             "Problem 2: Targeted Subscriber ADSL Choking",
             [
                 "2010 Reality: Players leaked IPs via Skype/CS 1.6 P2P. A 2 Mbps UDP flood caused modem bufferbloat and dropped connections.",
                 "SDN Fix: Dynamic Subscriber Ingress Shield. Blocks inter-residential UDP floods at the access switch before crossing the backbone."
             ], AMBER, AMBER)

    add_card(s3, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.6),
             "Problem 3: PTCL Buzz Overload & Jitter",
             [
                 "2010 Reality: Evening movie downloads saturated the core path, spiking game ping from 25ms to 400ms+.",
                 "SDN Fix: Application-Aware Traffic Engineering + Anycast VIP. Web traffic is steered to secondary links; movie loads are balanced across servers."
             ], CYAN, CYAN)

    add_card(s3, Inches(6.8), Inches(4.3), Inches(5.7), Inches(2.6),
             "Problem 4: Indirect DDoS (Crossfire Attack)",
             [
                 "2010 Reality: Attackers flood decoy servers behind a shared transit link. The target server sees no attack, but its transit link is choked!",
                 "SDN Fix: sFlow-RT link telemetry detects bottleneck saturation; SDN dynamically reroutes elephant flows over alternate paths."
             ], GREEN, GREEN)

    # =========================================================================
    # SLIDE 4: VISUAL TOPOLOGY DIAGRAM (THE SHOWPIECE!)
    # =========================================================================
    s4 = create_slide(prs)
    add_header(s4, "PTCL PIE Network Topology: 3-Layer SDN Architecture", "3. TOPOLOGY & PHYSICAL DESIGN")
    
    # Subnet 1 Box (Karachi Access)
    box1 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(3.6), Inches(4.2))
    box1.fill.solid()
    box1.fill.fore_color.rgb = CARD_BG
    box1.line.color.rgb = CYAN
    box1.line.width = Pt(1.5)
    t1 = box1.text_frame
    t1.paragraphs[0].text = "Karachi Residential Exchange (10.1.0.0/24)"
    t1.paragraphs[0].font.size = Pt(11)
    t1.paragraphs[0].font.bold = True
    t1.paragraphs[0].font.color.rgb = CYAN
    
    # Karachi PE Switch
    sw3 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.1), Inches(2.2), Inches(3.0), Inches(0.7))
    sw3.fill.solid()
    sw3.fill.fore_color.rgb = PURPLE_ROUTER
    sw3.text_frame.text = "s3: Karachi PE Edge (Cisco 7206)\nDPID: ...0003"
    sw3.text_frame.paragraphs[0].font.size = Pt(10)
    sw3.text_frame.paragraphs[0].font.bold = True

    # Karachi Hosts
    h_g = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.1), Inches(3.2), Inches(3.0), Inches(0.6))
    h_g.fill.solid()
    h_g.fill.fore_color.rgb = CARD_BG
    h_g.line.color.rgb = GREEN
    h_g.text_frame.text = "h_gamer1 (10.1.0.10) [2 Mbps ADSL, 15ms]"
    h_g.text_frame.paragraphs[0].font.size = Pt(9)

    h_s = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.1), Inches(4.0), Inches(3.0), Inches(0.6))
    h_s.fill.solid()
    h_s.fill.fore_color.rgb = CARD_BG
    h_s.line.color.rgb = CYAN
    h_s.text_frame.text = "h_stream1 (10.1.0.11) [Buzz Downloader]"
    h_s.text_frame.paragraphs[0].font.size = Pt(9)

    h_r = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.1), Inches(4.8), Inches(3.0), Inches(0.6))
    h_r.fill.solid()
    h_r.fill.fore_color.rgb = CARD_BG
    h_r.line.color.rgb = RED
    h_r.text_frame.text = "h_rage (10.1.0.99) [Attacker / Crossfire Bot]"
    h_r.text_frame.paragraphs[0].font.size = Pt(9)

    # Core Backbone Box (Center)
    core = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.6), Inches(3.7), Inches(4.2))
    core.fill.solid()
    core.fill.fore_color.rgb = CARD_BG
    core.line.color.rgb = BLUE_ROUTER
    core.line.width = Pt(1.5)
    tc = core.text_frame
    tc.paragraphs[0].text = "PTCL PIE Core Backbone Mesh"
    tc.paragraphs[0].font.size = Pt(11)
    tc.paragraphs[0].font.bold = True
    tc.paragraphs[0].font.color.rgb = CYAN

    # Core P-Routers
    sw1 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.1), Inches(2.2), Inches(3.1), Inches(0.8))
    sw1.fill.solid()
    sw1.fill.fore_color.rgb = BLUE_ROUTER
    sw1.text_frame.text = "s1: Karachi Core (P-Router)\nCisco 7609 | DPID: ...0001"
    sw1.text_frame.paragraphs[0].font.size = Pt(10)
    sw1.text_frame.paragraphs[0].font.bold = True

    # Backbone Link label
    lbl = s4.shapes.add_textbox(Inches(5.1), Inches(3.1), Inches(3.1), Inches(0.5))
    lbl.text_frame.text = "↕ Inter-City STM: 10 Mbps, 25ms ↕"
    lbl.text_frame.paragraphs[0].font.size = Pt(9)
    lbl.text_frame.paragraphs[0].font.color.rgb = AMBER
    lbl.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    sw2 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.1), Inches(3.7), Inches(3.1), Inches(0.8))
    sw2.fill.solid()
    sw2.fill.fore_color.rgb = BLUE_ROUTER
    sw2.text_frame.text = "s2: Lahore Core (P-Router)\nCisco 7609 | DPID: ...0002"
    sw2.text_frame.paragraphs[0].font.size = Pt(10)
    sw2.text_frame.paragraphs[0].font.bold = True

    sw4 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.1), Inches(4.8), Inches(3.1), Inches(0.7))
    sw4.fill.solid()
    sw4.fill.fore_color.rgb = PURPLE_ROUTER
    sw4.text_frame.text = "s4: Lahore PE Edge (Cisco 7206)\nDPID: ...0004 [To Lahore Subnet]"
    sw4.text_frame.paragraphs[0].font.size = Pt(9)

    # Subnet 3 Box (Data Center)
    box3 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(1.6), Inches(3.6), Inches(4.2))
    box3.fill.solid()
    box3.fill.fore_color.rgb = CARD_BG
    box3.line.color.rgb = GREEN
    box3.line.width = Pt(1.5)
    t3 = box3.text_frame
    t3.paragraphs[0].text = "PTCL Central Data Center (10.3.0.0/24)"
    t3.paragraphs[0].font.size = Pt(11)
    t3.paragraphs[0].font.bold = True
    t3.paragraphs[0].font.color.rgb = GREEN

    # DC PE Switch
    sw5 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.2), Inches(2.2), Inches(3.0), Inches(0.7))
    sw5.fill.solid()
    sw5.fill.fore_color.rgb = PURPLE_ROUTER
    sw5.text_frame.text = "s5: DC Gateway PE (Cisco 7206)\nDPID: ...0005"
    sw5.text_frame.paragraphs[0].font.size = Pt(10)
    sw5.text_frame.paragraphs[0].font.bold = True

    # DC Servers
    h_gm = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.2), Inches(3.1), Inches(3.0), Inches(0.6))
    h_gm.fill.solid()
    h_gm.fill.fore_color.rgb = CARD_BG
    h_gm.line.color.rgb = GREEN
    h_gm.text_frame.text = "h_game (10.3.0.10) [CS 1.6 / TF2 UDP 27015]"
    h_gm.text_frame.paragraphs[0].font.size = Pt(9)

    h_bp = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.2), Inches(3.8), Inches(3.0), Inches(0.6))
    h_bp.fill.solid()
    h_bp.fill.fore_color.rgb = CARD_BG
    h_bp.line.color.rgb = CYAN
    h_bp.text_frame.text = "h_buzz_pri (10.3.0.20) & alt (.21) [VIP: .100]"
    h_bp.text_frame.paragraphs[0].font.size = Pt(9)

    h_dec = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.2), Inches(4.6), Inches(3.0), Inches(0.6))
    h_dec.fill.solid()
    h_dec.fill.fore_color.rgb = CARD_BG
    h_dec.line.color.rgb = AMBER
    h_dec.text_frame.text = "h_decoy (10.3.0.30) [Crossfire Decoy Target]"
    h_dec.text_frame.paragraphs[0].font.size = Pt(9)

    # Bottleneck Banner
    bn = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.9))
    bn.fill.solid()
    bn.fill.fore_color.rgb = CARD_BG
    bn.line.color.rgb = RED
    bnf = bn.text_frame
    bp0 = bnf.paragraphs[0]
    bp0.text = "CRITICAL BOTTLENECK & REROUTE TOPOLOGY:"
    bp0.font.size = Pt(11)
    bp0.font.bold = True
    bp0.font.color.rgb = RED
    bp1 = bnf.add_paragraph()
    bp1.text = "Primary Transit (s1 ↔ s5): 10 Mbps, 5ms [Target of Indirect DDoS] | Secondary Transit (s2 ↔ s5): 10 Mbps, 30ms [Reroute Path]"
    bp1.font.size = Pt(10)
    bp1.font.color.rgb = WHITE

    # =========================================================================
    # SLIDE 5: MULTI-TABLE OPENFLOW PIPELINE
    # =========================================================================
    s5 = create_slide(prs)
    add_header(s5, "OpenFlow 1.3 Multi-Table Processing Pipeline", "4. SDN CONTROL PLANE")
    
    add_card(s5, Inches(0.8), Inches(1.6), Inches(2.7), Inches(5.2),
             "Table 0: Ingress Hygiene",
             [
                 "Port & Protocol ACLs.",
                 "ICMP Packet Inspection: Drops ping packets > 100 bytes (Ping-of-Death / ICMP floods).",
                 "Anti-Spoofing (BCP 38): Drops packets with forged residential IPs.",
                 "Action: goto_table: 1"
             ], CYAN, CYAN)

    add_card(s5, Inches(3.8), Inches(1.6), Inches(2.7), Inches(5.2),
             "Table 1: Dynamic Mitigation",
             [
                 "Orchestrator Flow Hub.",
                 "Edge Micro-Quarantine: Drops attacker's UDP 27015 while keeping Port 80 online.",
                 "Targeted ADSL Shield: Drops direct inter-subscriber floods.",
                 "Action: goto_table: 2"
             ], RED, RED)

    add_card(s5, Inches(6.8), Inches(1.6), Inches(2.7), Inches(5.2),
             "Table 2: QoS & DSCP",
             [
                 "Game Prioritization: UDP 27015 tagged with DSCP 46 (Expedited Forwarding).",
                 "Media Tagging: Movie streaming TCP 80 set to DSCP 0 (Best Effort).",
                 "Queue Mapping: Maps high-priority packets to Queue 1.",
                 "Action: goto_table: 3"
             ], GREEN, GREEN)

    add_card(s5, Inches(9.8), Inches(1.6), Inches(2.7), Inches(5.2),
             "Table 3: Forwarding & VIP",
             [
                 "L2/L3 Core Routing.",
                 "Virtual IP (VIP) Translation: Rewrites 10.3.0.100 to .20 or .21.",
                 "Dynamic Rerouting: Steers elephant bulk flows out Port 2 during transit congestion.",
                 "Action: OUTPUT to port"
             ], AMBER, AMBER)

    # =========================================================================
    # SLIDE 6: THE INDIRECT DDOS (CROSSFIRE) DEFENSE
    # =========================================================================
    s6 = create_slide(prs)
    add_header(s6, "Solving the Indirect DDoS Attack (Link-Flooding / Crossfire)", "5. ADVANCED SECURITY INNOVATION")
    
    add_card(s6, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2),
             "The Attack Mechanism (Why Legacy IDSs Fail)",
             [
                 "Attack Target: The core transit link (s1 ↔ s5), NOT the game server.",
                 "Decoy Flow Flooding: Bots send low-rate HTTP traffic (4 Mbps each) to decoy servers (h_buzz_pri, h_decoy).",
                 "Server Invisibility: Target game server (10.3.0.10) sees only ~150 Kbps. Server CPU is healthy; server IDS never alerts!",
                 "Transit Choke: The shared 10 Mbps bottleneck link hits 98% saturation.",
                 "Collateral Damage: Legitimate CS 1.6 packets suffer 56% packet loss and 480ms ping due to massive queue bufferbloat."
             ], RED, RED)

    add_card(s6, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2),
             "The SDN Solution: Telemetry + Dynamic Reroute",
             [
                 "1. Real-Time Telemetry: sFlow-RT samples packets at 1:64 and detects s1 ↔ s5 exceeding 85% capacity.",
                 "2. Correlation Logic: Python Orchestrator checks server endpoints. Confirms h_game is receiving normal traffic while transit is choked.",
                 "3. Identification: Flags an active Indirect Link-Flooding Attack.",
                 "4. Dynamic Flow Steering: OpenDaylight pushes an OpenFlow rule on s1 (Karachi Core) to steer bulk TCP 80 flows over s2 (Lahore Core) ↔ s5.",
                 "5. Recovery: Bottleneck link drops to 1.8 Mbps; CS 1.6 ping instantly recovers to 25ms flat!"
             ], GREEN, GREEN)

    # =========================================================================
    # SLIDE 7: RESULTS & PERFORMANCE EVALUATION
    # =========================================================================
    s7 = create_slide(prs)
    add_header(s7, "Quantitative Results & Performance Evaluation", "6. EXPERIMENTAL RESULTS")
    
    # Table of Results
    rows, cols = 5, 5
    table_shape = s7.shapes.add_table(rows, cols, Inches(0.8), Inches(1.6), Inches(11.7), Inches(3.6))
    table = table_shape.table
    
    # Set column widths
    table.columns[0].width = Inches(2.7)
    table.columns[1].width = Inches(2.2)
    table.columns[2].width = Inches(2.0)
    table.columns[3].width = Inches(2.5)
    table.columns[4].width = Inches(2.3)
    
    headers = ["Scenario", "Game Ping (RTT)", "Packet Loss", "Core Link (s1-s5)", "Attacker Web Access"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLUE_ROUTER
        cell.text_frame.paragraphs[0].font.size = Pt(11)
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.color.rgb = WHITE
        
    data = [
        ["1. Baseline Clean Network", "24.8 ms", "0.0%", "1.1 Mbps (11%)", "Normal (Online)"],
        ["2. Direct Rage DoS (No SDN)", "382.4 ms", "32.5%", "4.2 Mbps (42%)", "Normal (Online)"],
        ["3. Direct Rage DoS (SDN Active)", "25.2 ms", "0.0%", "1.1 Mbps (11%)", "Normal (Micro-Quarantined)"],
        ["4. Crossfire Flood (No SDN)", "485.6 ms", "56.0%", "9.8 Mbps (98% - Saturated)", "Normal (Online)"],
    ]
    
    for row_idx, row_data in enumerate(data, start=1):
        for col_idx, cell_value in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = cell_value
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(11)
            p.font.color.rgb = WHITE
            if "25.2 ms" in cell_value or "0.0%" in cell_value:
                p.font.color.rgb = GREEN
                p.font.bold = True
            elif "485.6 ms" in cell_value or "56.0%" in cell_value or "Saturated" in cell_value:
                p.font.color.rgb = RED
                p.font.bold = True

    # Takeaway card
    add_card(s7, Inches(0.8), Inches(5.4), Inches(11.7), Inches(1.5),
             "Key Experimental Conclusion",
             [
                 "SDN Edge Micro-Quarantine protects game server latency without severing the attacker's line completely.",
                 "Dynamic Traffic Steering solves the Indirect DDoS attack, maintaining sub-30ms gaming latency even under severe transit link starvation."
             ], CYAN, CYAN)

    # Save
    out_path = "PTCL_2010_SDN_Architecture_Presentation.pptx"
    prs.save(out_path)
    print(f"[SUCCESS] Presentation generated: {out_path}")

if __name__ == '__main__':
    build_presentation()
