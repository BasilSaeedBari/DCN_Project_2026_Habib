#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) Modern FTTH/GPON + PIE Optical Core SDN Mininet Topology
Course: Data Communication and Networking (DCN) - Fall 2026, Habib University

Models modern PTCL FlashFiber (FTTH/GPON) with OpenFlow 1.3 SDN control:
- Residential FlashFiber ONTs (100 Mbps - 1 Gbps tiers, 1:10 scaled for Mininet HTB fidelity)
- Shared GPON OLT Ports (s1: KHI-OLT, s2: LHR-OLT) modeling the 1.244 Gbps shared upstream bottleneck
- Metro BNG / PE Switches (s3: KHI-BNG, s4: LHR-BNG) with multi-table OpenFlow 1.3 pipelines
- PIE Optical Core (s5: PIE-KHI, s6: PIE-LHR) with primary & backup inter-city trunks
- Submarine Cable & Local CDN Gateway (s7: GW-SUB hosting SEA-ME-WE / PEACE / Game & CDN servers)

Pipeline Stage 1 & 2: Mininet Topology -> OpenFlow 1.3 Switches (OVS) -> External SDN Controller (ODL)
"""

import argparse
import os
import socket
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import info, setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController

# 1:10 Bandwidth Scaling Table (preserves exact GPON / BNG / PIE oversubscription ratios in Mininet)
#   100 Mbps Mininet == 1.0 Gbps FlashFiber ONT
#   125 Mbps Mininet == 1.244 Gbps Shared GPON Upstream (OLT -> BNG)
#   200 Mbps Mininet == 20 Gbps Submarine Gateway Primary/Backup Trunk (PIE -> GW-SUB)
#   300 Mbps Mininet == 30 Gbps Inter-City PIE Optical Trunk (PIE-KHI <-> PIE-LHR)


def create_ptcl_flashfiber_topology(controller_ip="127.0.0.1", controller_port=6653, sflow_ip=None):
    net = Mininet(
        controller=None,
        switch=OVSSwitch,
        link=TCLink,
        autoSetMacs=True,
        autoStaticArp=True,
    )

    info("*** Adding External SDN Controller (OpenDaylight / ONOS)\n")
    try:
        ctrl_ip = socket.gethostbyname(controller_ip)
    except Exception:
        ctrl_ip = controller_ip
    c0 = net.addController(
        name="c0",
        controller=RemoteController,
        ip=ctrl_ip,
        port=controller_port,
    )

    info("*** Adding OpenFlow 1.3 Switches (GPON OLT -> Metro BNG -> PIE Core -> Submarine GW)\n")
    sw_opts = dict(protocols="OpenFlow13", failMode="standalone")
    s_olt_khi = net.addSwitch("s1", dpid="0000000000000001", **sw_opts)  # Karachi GPON OLT
    s_olt_lhr = net.addSwitch("s2", dpid="0000000000000002", **sw_opts)  # Lahore GPON OLT
    s_bng_khi = net.addSwitch("s3", dpid="0000000000000003", **sw_opts)  # Karachi Metro BNG/PE
    s_bng_lhr = net.addSwitch("s4", dpid="0000000000000004", **sw_opts)  # Lahore Metro BNG/PE
    s_pie_khi = net.addSwitch("s5", dpid="0000000000000005", **sw_opts)  # PIE Karachi Optical Core
    s_pie_lhr = net.addSwitch("s6", dpid="0000000000000006", **sw_opts)  # PIE Lahore Optical Core
    s_gw_sub = net.addSwitch("s7", dpid="0000000000000007", **sw_opts)   # Submarine & CDN Gateway

    info("*** Adding Karachi FlashFiber ONT Subscribers (10.10.0.0/24)\n")
    h_gamer_khi = net.addHost("h_gamer_k", ip="10.10.0.10/24", defaultRoute="via 10.10.0.1")
    h_4k_khi = net.addHost("h_4k_k", ip="10.10.0.11/24", defaultRoute="via 10.10.0.1")
    h_cloud_khi = net.addHost("h_cloud_k", ip="10.10.0.12/24", defaultRoute="via 10.10.0.1")
    h_bot_khi1 = net.addHost("h_bot_k1", ip="10.10.0.91/24", defaultRoute="via 10.10.0.1")  # Compromised 1G ONT
    h_bot_khi2 = net.addHost("h_bot_k2", ip="10.10.0.92/24", defaultRoute="via 10.10.0.1")  # Compromised 250M ONT

    info("*** Adding Lahore FlashFiber ONT Subscribers (10.20.0.0/24)\n")
    h_voip_lhr = net.addHost("h_voip_l", ip="10.20.0.10/24", defaultRoute="via 10.20.0.1")
    h_4k_lhr = net.addHost("h_4k_l", ip="10.20.0.11/24", defaultRoute="via 10.20.0.1")
    h_bot_lhr1 = net.addHost("h_bot_l1", ip="10.20.0.91/24", defaultRoute="via 10.20.0.1")

    info("*** Adding Submarine / Regional CDN & Game Servers (10.30.0.0/24)\n")
    h_game_srv = net.addHost("h_game_s", ip="10.30.0.10/24", defaultRoute="via 10.30.0.1")
    h_cdn_pri = net.addHost("h_cdn_p", ip="10.30.0.20/24", defaultRoute="via 10.30.0.1")
    h_cdn_alt = net.addHost("h_cdn_a", ip="10.30.0.21/24", defaultRoute="via 10.30.0.1")
    h_decoy = net.addHost("h_decoy", ip="10.30.0.30/24", defaultRoute="via 10.30.0.1")  # Crossfire LFA decoy

    info("*** Creating FlashFiber FTTH Access Links (50M-1G Scaled 1:10)\n")
    ont_1g = dict(bw=100, delay="2ms", max_queue_size=120, use_htb=True)
    ont_250m = dict(bw=50, delay="3ms", max_queue_size=80, use_htb=True)

    net.addLink(h_gamer_khi, s_olt_khi, **ont_250m)
    net.addLink(h_4k_khi, s_olt_khi, **ont_1g)
    net.addLink(h_cloud_khi, s_olt_khi, **ont_1g)
    net.addLink(h_bot_khi1, s_olt_khi, **ont_1g)
    net.addLink(h_bot_khi2, s_olt_khi, **ont_250m)

    net.addLink(h_voip_lhr, s_olt_lhr, **ont_250m)
    net.addLink(h_4k_lhr, s_olt_lhr, **ont_1g)
    net.addLink(h_bot_lhr1, s_olt_lhr, **ont_1g)

    info("*** Creating Shared GPON OLT -> Metro BNG Uplinks (1.244 Gbps Upstream Bottleneck)\n")
    net.addLink(s_olt_khi, s_bng_khi, bw=125, delay="2ms", max_queue_size=100, use_htb=True)
    net.addLink(s_olt_lhr, s_bng_lhr, bw=125, delay="2ms", max_queue_size=100, use_htb=True)

    info("*** Creating Metro BNG -> PIE Optical Core Trunks\n")
    net.addLink(s_bng_khi, s_pie_khi, bw=250, delay="3ms", max_queue_size=200, use_htb=True)
    net.addLink(s_bng_lhr, s_pie_lhr, bw=250, delay="3ms", max_queue_size=200, use_htb=True)

    info("*** Creating Inter-City PIE Optical Core & Submarine Gateway Trunks\n")
    # Inter-city Karachi <-> Lahore Optical Backbone
    net.addLink(s_pie_khi, s_pie_lhr, bw=300, delay="14ms", max_queue_size=300, use_htb=True)
    # Primary Submarine Gateway Trunk (PIE-KHI <-> GW-SUB): Critical Crossfire Target
    net.addLink(s_pie_khi, s_gw_sub, bw=200, delay="4ms", max_queue_size=120, use_htb=True)
    # Secondary / Alternate Submarine Gateway Trunk (PIE-LHR <-> GW-SUB): CFR-RL Reroute Target
    net.addLink(s_pie_lhr, s_gw_sub, bw=200, delay="16ms", max_queue_size=200, use_htb=True)

    info("*** Creating Data Center / Submarine Server Links\n")
    srv_opts = dict(bw=500, delay="1ms", max_queue_size=1000, use_htb=True)
    for host in (h_game_srv, h_cdn_pri, h_cdn_alt, h_decoy):
        net.addLink(host, s_gw_sub, **srv_opts)

    info("*** Starting PTCL FlashFiber Network\n")
    net.build()
    c0.start()
    for sw in (s_olt_khi, s_olt_lhr, s_bng_khi, s_bng_lhr, s_pie_khi, s_pie_lhr, s_gw_sub):
        sw.start([c0])

    if sflow_ip:
        try:
            sf_ip = socket.gethostbyname(sflow_ip)
        except Exception:
            sf_ip = sflow_ip
        info(f"*** Enabling sFlow v5 telemetry export on s1..s7 -> {sf_ip}:6343\n")
        for idx in range(1, 8):
            sw = f"s{idx}"
            cmd = (
                f'ovs-vsctl -- --id=@sflow create sflow target=\\"{sf_ip}:6343\\" '
                f"header=128 sampling=64 polling=1 -- set bridge {sw} sflow=@sflow"
            )
            os.system(cmd)

    info("*** PTCL FlashFiber 2026 Topology Ready.\n")
    CLI(net)
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    parser = argparse.ArgumentParser(description="PTCL FlashFiber 2026 SDN Mininet Topology")
    parser.add_argument("--controller-ip", default="127.0.0.1")
    parser.add_argument("--controller-port", type=int, default=6653)
    parser.add_argument("--sflow-ip", default="127.0.0.1")
    args = parser.parse_args()
    create_ptcl_flashfiber_topology(args.controller_ip, args.controller_port, args.sflow_ip)
