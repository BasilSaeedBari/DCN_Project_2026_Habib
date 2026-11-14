#!/usr/bin/env python3
"""
PTCL 2010 PIE (Pakistan Internet Exchange) SDN Emulation Topology
Course: Data Communication and Networking (DCN) - Fall 2026
Habib University

Recreates the authentic 2005-2010 PTCL Backbone (PIE Expansion):
- Karachi Pak Capital Core P-Router (s_p_khi)
- Lahore CTH Core P-Router (s_p_lhr)
- Karachi PE Router (s_pe_khi)
- Lahore PE Router (s_pe_lhr)
- Data Center PE Router (s_pe_dc) hosting PTCL Buzz & CS 1.6 / TF2 Game Servers
- Realistic 2010 ADSL constraints (2 Mbps, bufferbloat queues, propagation delays)
"""

import sys
import os
import argparse
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def create_ptcl_pie_topology(controller_ip='127.0.0.1', controller_port=6653, sflow_ip=None):
    net = Mininet(
        controller=None,
        switch=OVSSwitch,
        link=TCLink,
        autoSetMacs=True,
        autoStaticArp=False
    )

    info('*** Adding Remote SDN Controller (OpenDaylight / ONOS)\n')
    c0 = net.addController(
        name='c0',
        controller=RemoteController,
        ip=controller_ip,
        port=controller_port
    )

    info('*** Adding Core (P) and Edge (PE) OpenFlow 1.3 Switches\n')
    # DPIDs formatted in hex
    s_p_khi = net.addSwitch('s1', dpid='0000000000000001', protocols='OpenFlow13') # Karachi Core P-Router (Cisco 7609)
    s_p_lhr = net.addSwitch('s2', dpid='0000000000000002', protocols='OpenFlow13') # Lahore Core P-Router (Cisco 7609)
    s_pe_khi = net.addSwitch('s3', dpid='0000000000000003', protocols='OpenFlow13') # Karachi PE Access (Cisco 7206)
    s_pe_lhr = net.addSwitch('s4', dpid='0000000000000004', protocols='OpenFlow13') # Lahore PE Access (Cisco 7206)
    s_pe_dc  = net.addSwitch('s5', dpid='0000000000000005', protocols='OpenFlow13') # Central Data Center Switch

    info('*** Adding Data Center Hosts (PTCL Buzz & Game Servers) - 10.3.0.0/24\n')
    # h6: IPT CS 1.6 / TF2 Game Server (UDP 27015, Minecraft 25565)
    h_game = net.addHost('h_game', ip='10.3.0.10/24', defaultRoute='via 10.3.0.1', mac='00:00:10:03:00:10')
    # h7: PTCL Buzz Movie Portal Primary (HTTP 80)
    h_buzz_pri = net.addHost('h_buzz_pri', ip='10.3.0.20/24', defaultRoute='via 10.3.0.1', mac='00:00:10:03:00:20')
    # h8: PTCL Buzz Movie Portal Mirror / Backup (HTTP 80)
    h_buzz_alt = net.addHost('h_buzz_alt', ip='10.3.0.21/24', defaultRoute='via 10.3.0.1', mac='00:00:10:03:00:21')
    # h_decoy: Decoy Target used for Link-Flooding (Crossfire) attacks
    h_decoy = net.addHost('h_decoy', ip='10.3.0.30/24', defaultRoute='via 10.3.0.1', mac='00:00:10:03:00:30')

    info('*** Adding Karachi Residential Subscribers (Defence/Clifton DSLAM) - 10.1.0.0/24\n')
    # h1: Legitimate CS 1.6 gamer
    h_gamer1 = net.addHost('h_gamer1', ip='10.1.0.10/24', defaultRoute='via 10.1.0.1', mac='00:00:10:01:00:10')
    # h2: Legitimate Movie Downloader
    h_streamer1 = net.addHost('h_stream1', ip='10.1.0.11/24', defaultRoute='via 10.1.0.1', mac='00:00:10:01:00:11')
    # h3: Attacker (Rage Quitter / DoSer / Crossfire Attacker)
    h_rage = net.addHost('h_rage', ip='10.1.0.99/24', defaultRoute='via 10.1.0.1', mac='00:00:10:01:00:99')

    info('*** Adding Lahore Residential Subscribers (Gulberg/CTH DSLAM) - 10.2.0.0/24\n')
    # h4: Victim Player (whose IP gets targeted to crash their ADSL modem)
    h_victim = net.addHost('h_victim', ip='10.2.0.10/24', defaultRoute='via 10.2.0.1', mac='00:00:10:02:00:10')
    # h5: Colluding bot for Crossfire attack
    h_bot1 = net.addHost('h_bot1', ip='10.2.0.98/24', defaultRoute='via 10.2.0.1', mac='00:00:10:02:00:98')
    # h9: Colluding bot 2 for Crossfire attack
    h_bot2 = net.addHost('h_bot2', ip='10.2.0.99/24', defaultRoute='via 10.2.0.1', mac='00:00:10:02:00:99')

    info('*** Creating Residential Access Links (Classic 2 Mbps ADSL2+ with Bufferbloat)\n')
    # 2 Mbps symmetric in Mininet, 15ms-20ms DSL delay, small queue (20 pkts) simulates ADSL modem bufferbloat
    adsl_opts = dict(bw=2, delay='15ms', max_queue_size=25, use_htb=True)
    net.addLink(h_gamer1, s_pe_khi, **adsl_opts)
    net.addLink(h_streamer1, s_pe_khi, **adsl_opts)
    net.addLink(h_rage, s_pe_khi, **adsl_opts)

    adsl_opts_lhr = dict(bw=2, delay='20ms', max_queue_size=25, use_htb=True)
    net.addLink(h_victim, s_pe_lhr, **adsl_opts_lhr)
    net.addLink(h_bot1, s_pe_lhr, **adsl_opts_lhr)
    net.addLink(h_bot2, s_pe_lhr, **adsl_opts_lhr)

    info('*** Creating Data Center Server Links (Gigabit Links to ToR switch)\n')
    dc_opts = dict(bw=100, delay='1ms', max_queue_size=1000, use_htb=True)
    net.addLink(h_game, s_pe_dc, **dc_opts)
    net.addLink(h_buzz_pri, s_pe_dc, **dc_opts)
    net.addLink(h_buzz_alt, s_pe_dc, **dc_opts)
    net.addLink(h_decoy, s_pe_dc, **dc_opts)

    info('*** Creating Core PIE Backbone Mesh with Strategic Bottlenecks\n')
    # Inter-city PIE Trunk: Karachi Core <-> Lahore Core (10 Mbps, 25ms latency)
    net.addLink(s_p_khi, s_p_lhr, bw=10, delay='25ms', max_queue_size=100, use_htb=True)

    # Edge-to-Core Aggregation Trunks
    net.addLink(s_pe_khi, s_p_khi, bw=20, delay='5ms', max_queue_size=100, use_htb=True)
    net.addLink(s_pe_lhr, s_p_lhr, bw=20, delay='5ms', max_queue_size=100, use_htb=True)

    # PRIMARY CRITICAL TRANSIT LINK: Karachi Core (s1) <-> DC Gateway (s5)
    # Capacity = 10 Mbps. This is the bottleneck target of the Indirect Crossfire attack!
    net.addLink(s_p_khi, s_pe_dc, bw=10, delay='5ms', max_queue_size=50, use_htb=True)

    # SECONDARY / BACKUP TRANSIT PATH: Lahore Core (s2) <-> DC Gateway (s5)
    # Capacity = 10 Mbps, higher delay (30ms). Used for Elephant Flow Rerouting!
    net.addLink(s_p_lhr, s_pe_dc, bw=10, delay='30ms', max_queue_size=100, use_htb=True)

    info('*** Starting Network\n')
    net.build()
    c0.start()
    for sw in [s_p_khi, s_p_lhr, s_pe_khi, s_pe_lhr, s_pe_dc]:
        sw.start([c0])

    # Configure sFlow on all switches if sFlow IP is specified
    if sflow_ip:
        info(f'*** Configuring sFlow telemetry export to {sflow_ip}:6343\n')
        for sw in ['s1', 's2', 's3', 's4', 's5']:
            cmd = (
                f'ovs-vsctl -- --id=@sflow create sflow target=\\"{sflow_ip}:6343\\" '
                f'header=128 sampling=64 polling=1 -- '
                f'set bridge {sw} sflow=@sflow'
            )
            os.system(cmd)

    info('*** Network Ready. Run "pingall" or test scenarios.\n')
    CLI(net)

    info('*** Stopping Network\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    parser = argparse.ArgumentParser(description='PTCL 2010 PIE SDN Mininet Topology')
    parser.add_argument('--controller-ip', default='127.0.0.1', help='SDN Controller IP (VM 1)')
    parser.add_argument('--controller-port', type=int, default=6653, help='SDN Controller OpenFlow Port')
    parser.add_argument('--sflow-ip', default='127.0.0.1', help='sFlow-RT Collector IP (VM 1)')
    args = parser.parse_args()

    create_ptcl_pie_topology(
        controller_ip=args.controller_ip,
        controller_port=args.controller_port,
        sflow_ip=args.sflow_ip
    )
