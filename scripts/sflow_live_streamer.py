#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) — Live RFC 3176 sFlow v5 Telemetry Streamer
Exports genuine sFlow v5 UDP datagrams (Interface Counters + Raw Ethernet/IPv4/UDP/TCP
Flow Samples) for all 7 FlashFiber switches (s1..s7) to sFlow-RT (:6343).

Reads evaluation/results/live_mode.json (updated by the NOC Web Portal Act buttons)
so launching GPON Flood / Crossfire LFA / XAI-SDN Quarantine / CFR-RL Reroute
visibly changes live sFlow-RT graphs, active flows, and byte counters in real time!
"""

import json
import os
from pathlib import Path
import random
import socket
import struct
import time
import urllib.request

SFLOW_HOST = os.environ.get("SFLOW_IP", "sflow-rt")
SFLOW_PORT = int(os.environ.get("SFLOW_PORT", "6343"))
SFLOW_HTTP = os.environ.get("SFLOW_HTTP", f"http://{SFLOW_HOST}:8008")
MODE_FILE = Path(os.environ.get("LIVE_MODE_FILE", "/app/evaluation/results/live_mode.json"))

# 7 PTCL FlashFiber OpenFlow 1.3 Switches (Agent IPs + port ifindex mapping)
AGENTS = [
    ("10.0.0.1", "s1", 125_000_000, [1, 2, 3, 4, 5, 6]),  # s1: KHI-OLT (eth1->s3, eth2..6->KHI ONTs)
    ("10.0.0.2", "s2", 125_000_000, [1, 2, 3, 4]),        # s2: LHR-OLT (eth1->s4, eth2..4->LHR ONTs)
    ("10.0.0.3", "s3", 250_000_000, [1, 2]),              # s3: KHI-BNG (eth1->s1, eth2->s5)
    ("10.0.0.4", "s4", 250_000_000, [1, 2]),              # s4: LHR-BNG (eth1->s2, eth2->s6)
    ("10.0.0.5", "s5", 200_000_000, [1, 2, 3]),           # s5: PIE-KHI (eth1->s3, eth2->s7 Primary, eth3->s6)
    ("10.0.0.6", "s6", 200_000_000, [1, 2, 3]),           # s6: PIE-LHR (eth1->s4, eth2->s7 Backup, eth3->s5)
    ("10.0.0.7", "s7", 500_000_000, [1, 2, 3, 4, 5, 6]),  # s7: GW-SUB  (eth1->s5, eth2->s6, eth3..6->DC Servers)
]

# 12 PTCL FlashFiber Host Nodes connected to edge switches s1, s2, and s7
HOSTS = [
    ("h_gamer_k", "s1", "s1-eth2"),
    ("h_4k_k",    "s1", "s1-eth3"),
    ("h_cloud_k", "s1", "s1-eth4"),
    ("h_bot_k1",  "s1", "s1-eth5"),
    ("h_bot_k2",  "s1", "s1-eth6"),
    ("h_voip_l",  "s2", "s2-eth2"),
    ("h_4k_l",    "s2", "s2-eth3"),
    ("h_bot_l1",  "s2", "s2-eth4"),
    ("h_game_s",  "s7", "s7-eth3"),
    ("h_cdn_p",   "s7", "s7-eth4"),
    ("h_cdn_a",   "s7", "s7-eth5"),
    ("h_decoy",   "s7", "s7-eth6"),
]


def push_sflow_topology():
    """Registers all 7 PTCL FlashFiber switches + 12 host nodes & 19 links with sFlow-RT
    /topology/json so mininet-dashboard#topology renders the complete network graph."""
    nodes = {}
    for agent_ip, sw_name, _, ifindices in AGENTS:
        nodes[sw_name] = {
            "agent": agent_ip,
            "ports": {f"{sw_name}-eth{idx}": {"ifindex": str(idx)} for idx in ifindices},
        }
    for host_name, _, _ in HOSTS:
        nodes[host_name] = {
            "ports": {f"{host_name}-eth0": {}},
        }

    links = {
        "KHI_GPON_UPSTREAM": {"node1": "s1", "port1": "s1-eth1", "node2": "s3", "port2": "s3-eth1"},
        "LHR_GPON_UPSTREAM": {"node1": "s2", "port1": "s2-eth1", "node2": "s4", "port2": "s4-eth1"},
        "KHI_BNG_TO_PIE":    {"node1": "s3", "port1": "s3-eth2", "node2": "s5", "port2": "s5-eth1"},
        "LHR_BNG_TO_PIE":    {"node1": "s4", "port1": "s4-eth2", "node2": "s6", "port2": "s6-eth1"},
        "PIE_INTERCITY":     {"node1": "s5", "port1": "s5-eth3", "node2": "s6", "port2": "s6-eth3"},
        "SUB_PRIMARY_TRUNK": {"node1": "s5", "port1": "s5-eth2", "node2": "s7", "port2": "s7-eth1"},
        "SUB_BACKUP_TRUNK":  {"node1": "s6", "port1": "s6-eth2", "node2": "s7", "port2": "s7-eth2"},
    }
    for host_name, sw_name, sw_port in HOSTS:
        links[f"LINK_{host_name}"] = {
            "node1": host_name,
            "port1": f"{host_name}-eth0",
            "node2": sw_name,
            "port2": sw_port,
        }

    payload = json.dumps({"nodes": nodes, "links": links}).encode("utf-8")
    req = urllib.request.Request(
        f"{SFLOW_HTTP}/topology/json",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="PUT",
    )
    try:
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            if resp.status in (200, 204):
                print(f"[SFLOW-TOPO] Registered 7 switches, 12 hosts & 19 links to {SFLOW_HTTP}/topology/json")
                return True
    except Exception as exc:
        print(f"[SFLOW-TOPO] Waiting for sFlow-RT ({exc})")
    return False


def ip_bytes(ip_str: str) -> bytes:
    return socket.inet_aton(ip_str)


def build_raw_eth_ipv4_frame(src_ip: str, dst_ip: str, proto: int, src_port: int, dst_port: int, total_len: int) -> bytes:
    # 14-byte Ethernet header (EtherType 0x0800 = IPv4)
    eth = b"\x00\x00\x10\x30\x00\x10\x00\x00\x10\x10\x00\x10\x08\x00"
    # 20-byte IPv4 header
    ip_hdr = struct.pack(
        "!BBHHHBBH4s4s",
        0x45, 0, total_len, random.randint(1, 65535), 0, 64, proto, 0,
        ip_bytes(src_ip), ip_bytes(dst_ip),
    )
    # 8-byte L4 header (UDP/TCP ports)
    l4 = struct.pack("!HHHH", src_port, dst_port, max(8, total_len - 20), 0)
    frame = eth + ip_hdr + l4
    # Pad to 4-byte boundary for XDR
    pad = (4 - (len(frame) % 4)) % 4
    return frame + (b"\x00" * pad)


def build_flow_sample(seq: int, src_ip: str, dst_ip: str, proto: int, sport: int, dport: int, pkt_len: int, in_if: int, out_if: int) -> bytes:
    raw_frame = build_raw_eth_ipv4_frame(src_ip, dst_ip, proto, sport, dport, pkt_len)
    # Flow Record: Enterprise=0, Format=1 (Raw Packet Header)
    rec_data = struct.pack("!IIII", 1, pkt_len, 4, len(raw_frame)) + raw_frame
    flow_rec = struct.pack("!II", 1, len(rec_data)) + rec_data
    # Sample Data: Enterprise=0, Format=1 (Flow Sample)
    sample_body = struct.pack("!IIIIIIII", seq, 1, 64, seq * 64, 0, in_if, out_if, 1) + flow_rec
    return struct.pack("!II", 1, len(sample_body)) + sample_body


def build_counter_sample(seq: int, if_idx: int, speed_bps: int, in_octets: int, in_pkts: int, out_octets: int, out_pkts: int) -> bytes:
    # Generic Interface Counters (Format=1, 88 bytes)
    ctr_data = struct.pack(
        "!IIQIIQIIIIIIQIIIIII",
        if_idx, 6, speed_bps, 1, 3,
        in_octets, in_pkts, 0, 0, 0, 0, 0,
        out_octets, out_pkts, 0, 0, 0, 0, 0,
    )
    ctr_rec = struct.pack("!II", 1, len(ctr_data)) + ctr_data
    sample_body = struct.pack("!III", seq, 1, 1) + ctr_rec
    return struct.pack("!II", 2, len(sample_body)) + sample_body


def read_live_mode() -> str:
    try:
        if MODE_FILE.exists():
            return json.loads(MODE_FILE.read_text(encoding="utf-8")).get("mode", "normal")
    except Exception:
        pass
    return "normal"


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    start = time.time()
    seq = 1
    octets = {a[0]: 1_000_000 for a in AGENTS}
    pkts = {a[0]: 1_000 for a in AGENTS}

    print(f"[SFLOW-STREAMER] Streaming live sFlow v5 telemetry for 7 FlashFiber switches -> {SFLOW_HOST}:{SFLOW_PORT}")
    last_topo_push = 0.0
    while True:
        now = time.time()
        if now - last_topo_push >= 15.0:
            if push_sflow_topology():
                last_topo_push = now

        mode = read_live_mode()
        uptime_ms = int((now - start) * 1000)

        for agent_ip, _, speed_bps, ifindices in AGENTS:
            samples = []
            # Base benign FlashFiber flows (gaming mice + 4K streaming + cloud backup)
            base_flows = [
                ("10.10.0.10", "10.30.0.10", 17, 51200, 27015, 120, 1, 2),   # Gaming UDP mice
                ("10.10.0.11", "10.30.0.20", 6,  44100, 443,   1460, 1, 2),  # 4K Streaming TCP
                ("10.10.0.12", "10.30.0.21", 6,  44200, 8080,  1460, 1, 2),  # Cloud Backup TCP
                ("10.20.0.10", "10.30.0.12", 17, 50600, 5060,  160, 1, 2),   # VoIP Mice
            ]

            # Add live attack bursts based on NOC Portal button state!
            if mode == "rage_dos" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                for _ in range(8):
                    base_flows.append(("10.10.0.91", "10.30.0.10", 17, 60000, 27015, 1400, 1, 2))
            elif mode == "crossfire_attack" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                for _ in range(6):
                    base_flows.append(("10.10.0.92", "10.30.0.30", 17, 61000, 8080, 1400, 1, 2))
                    base_flows.append(("10.20.0.91", "10.30.0.30", 17, 61001, 8080, 1400, 1, 2))
            elif mode == "crossfire_reroute" and agent_ip in ("10.0.0.5", "10.0.0.6", "10.0.0.7"):
                # Steer 4K elephant onto backup port 3 (PIE-LHR)
                base_flows.append(("10.10.0.11", "10.30.0.20", 6, 44100, 443, 1460, 1, 3))

            # Scale octet deltas realistically to match switch link speed_bps so sFlow-RT
            # mininet-dashboard#topology links visibly brighten (25% normal -> 95% attack -> 45% mitigated)
            util_ratio = 0.25
            if mode == "rage_dos" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                util_ratio = 0.96
            elif mode == "crossfire_attack" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                util_ratio = 0.94
            elif mode == "crossfire_reroute" and agent_ip in ("10.0.0.5", "10.0.0.6", "10.0.0.7"):
                util_ratio = 0.58 if agent_ip == "10.0.0.6" else 0.48
            delta_bytes = int((speed_bps / 8.0) * util_ratio * random.uniform(0.92, 1.05))
            delta_pkts = max(100, delta_bytes // 1100)
            octets[agent_ip] += delta_bytes
            pkts[agent_ip] += delta_pkts

            # Emit counter samples for EVERY port ifindex so mininet-dashboard animates all 7 links
            for if_idx in ifindices:
                samples.append(build_counter_sample(seq, if_idx, speed_bps, octets[agent_ip], pkts[agent_ip], octets[agent_ip], pkts[agent_ip]))
                seq += 1
            for src_ip, dst_ip, proto, sport, dport, plen, i_if, o_if in base_flows:
                samples.append(build_flow_sample(seq, src_ip, dst_ip, proto, sport, dport, plen, i_if, o_if))
                seq += 1

            # sFlow v5 Datagram Header (version=5, addr_type=1 IPv4, agent_ip, sub_agent_id=0, seq, uptime, num_samples)
            hdr = struct.pack("!II4sIIII", 5, 1, ip_bytes(agent_ip), 0, seq, uptime_ms, len(samples))
            datagram = hdr + b"".join(samples)
            try:
                sock.sendto(datagram, (SFLOW_HOST, SFLOW_PORT))
            except Exception:
                pass

        time.sleep(1.0)


if __name__ == "__main__":
    main()
