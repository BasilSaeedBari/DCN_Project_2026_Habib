#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) — Live RFC 3176 sFlow v5 Telemetry Streamer
Exports standards-compliant sFlow v5 UDP datagrams (Per-Interface Generic Counters
+ Full Ethernet/IPv4/TCP(20B)/UDP(8B) Raw Packet Flow Samples) for all 7 FlashFiber
switches (s1..s7) and 12 host links to sFlow-RT (:6343).

Reads evaluation/results/live_mode.json (updated by the NOC Web Portal) so launching
GPON Flood / Crossfire LFA / XAI-SDN Quarantine / CFR-RL Reroute produces smooth,
non-aliasing real-time Top Flows and Top Ports curves in sFlow-RT!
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


def ip_bytes(ip_str: str) -> bytes:
    return socket.inet_aton(ip_str)


def push_sflow_topology():
    """Registers all 7 switches, 12 hosts & 19 links with sFlow-RT /topology/json."""
    nodes = {}
    for agent_ip, sw_name, _, ifindices in AGENTS:
        nodes[sw_name] = {
            "agent": agent_ip,
            "ports": {f"{sw_name}-eth{idx}": {"ifindex": str(idx)} for idx in ifindices},
        }
    for host_name, _, _ in HOSTS:
        nodes[host_name] = {"ports": {f"{host_name}-eth0": {}}}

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


def _ipv4_checksum(hdr: bytes) -> int:
    s = 0
    for i in range(0, len(hdr), 2):
        s += (hdr[i] << 8) + hdr[i + 1]
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF


def build_raw_eth_ipv4_frame(src_ip: str, dst_ip: str, proto: int, src_port: int, dst_port: int, ip_total_len: int):
    """Builds a valid Ethernet (14B) + IPv4 (20B with RFC 791 checksum) + full TCP (20B) or UDP (8B) header."""
    eth = b"\x00\x00\x10\x30\x00\x10\x00\x00\x10\x10\x00\x10\x08\x00"
    ident = random.randint(1, 65535)
    ip_no_ck = struct.pack(
        "!BBHHHBBH4s4s",
        0x45, 0, ip_total_len, ident, 0, 64, proto, 0,
        ip_bytes(src_ip), ip_bytes(dst_ip),
    )
    cksum = _ipv4_checksum(ip_no_ck)
    ip_hdr = struct.pack(
        "!BBHHHBBH4s4s",
        0x45, 0, ip_total_len, ident, 0, 64, proto, cksum,
        ip_bytes(src_ip), ip_bytes(dst_ip),
    )
    if proto == 6:
        l4 = struct.pack("!HHIIBBHHH", src_port, dst_port, 1000, 2000, 0x50, 0x10, 65535, 0, 0)
    else:
        l4 = struct.pack("!HHHH", src_port, dst_port, max(8, ip_total_len - 20), 0)
    raw = eth + ip_hdr + l4
    header_len = len(raw)
    pad = (4 - (header_len % 4)) % 4
    return header_len, raw + (b"\x00" * pad)


def build_flow_sample(
    seq: int,
    sample_pool: int,
    sampling_rate: int,
    src_ip: str,
    dst_ip: str,
    proto: int,
    sport: int,
    dport: int,
    ip_len: int,
    in_if: int,
    out_if: int,
) -> bytes:
    header_len, padded_frame = build_raw_eth_ipv4_frame(src_ip, dst_ip, proto, sport, dport, ip_len)
    frame_len = 14 + ip_len + 4  # Ethernet + IP + FCS
    # Raw Packet Header record: protocol=1 (Ethernet), frame_len, stripped=4, header_len
    rec_data = struct.pack("!IIII", 1, frame_len, 4, header_len) + padded_frame
    flow_rec = struct.pack("!II", 1, len(rec_data)) + rec_data
    # RFC 3176 Flow Sample (format=1): source_id = in_if (ds_class=0, ds_index=in_if)
    sample_body = struct.pack(
        "!IIIIIIII",
        seq, in_if, sampling_rate, sample_pool, 0, in_if, out_if, 1,
    ) + flow_rec
    return struct.pack("!II", 1, len(sample_body)) + sample_body


def build_counter_sample(seq: int, if_idx: int, speed_bps: int, in_octets: int, in_pkts: int, out_octets: int, out_pkts: int) -> bytes:
    # Generic Interface Counters (format=1, 88 bytes)
    ctr_data = struct.pack(
        "!IIQIIQIIIIIIQIIIIII",
        if_idx, 6, speed_bps, 1, 3,
        in_octets, in_pkts, 0, 0, 0, 0, 0,
        out_octets, out_pkts, 0, 0, 0, 0, 0,
    )
    ctr_rec = struct.pack("!II", 1, len(ctr_data)) + ctr_data
    # RFC 3176 Counter Sample (format=2): source_id = if_idx (distinct per interface!)
    sample_body = struct.pack("!III", seq, if_idx, 1) + ctr_rec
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
    dgram_seq = {a[0]: 1 for a in AGENTS}
    ctr_seq = {(a[0], idx): 1 for a in AGENTS for idx in a[3]}
    flow_seq = {a[0]: 1 for a in AGENTS}
    sample_pool = {a[0]: 0 for a in AGENTS}
    octets = {(a[0], idx): 1_000_000 for a in AGENTS for idx in a[3]}
    pkts = {(a[0], idx): 1_000 for a in AGENTS for idx in a[3]}

    sampling_rate = 512
    last_topo_push = 0.0
    next_tick = time.time()

    print(f"[SFLOW-STREAMER] Streaming RFC 3176 sFlow v5 (1.000s paced) for 7 switches & 12 hosts -> {SFLOW_HOST}:{SFLOW_PORT}")
    while True:
        now = time.time()
        if now - last_topo_push >= 15.0:
            if push_sflow_topology():
                last_topo_push = now

        mode = read_live_mode()
        uptime_ms = int((now - start) * 1000)

        for agent_ip, _, speed_bps, ifindices in AGENTS:
            samples = []

            # Select active flows + realistic utilization per mode
            flows = [
                ("10.10.0.10", "10.30.0.10", 17, 51200, 27015, 120,  2, 1, 1),   # Gaming UDP mice
                ("10.10.0.11", "10.30.0.20", 6,  44100, 443,   1460, 3, 1, 4),   # 4K Streaming TCP
                ("10.10.0.12", "10.30.0.21", 6,  44200, 8080,  1460, 4, 1, 3),   # Cloud Backup TCP
                ("10.20.0.10", "10.30.0.12", 17, 50600, 5060,  160,  2, 1, 1),   # VoIP Mice
            ]
            util_ratio = 0.24

            if mode == "rage_dos" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                flows.append(("10.10.0.91", "10.30.0.10", 17, 60000, 27015, 1400, 5 if agent_ip == "10.0.0.1" else 1, 1 if agent_ip == "10.0.0.1" else 2, 14))
                util_ratio = 0.94
            elif mode == "crossfire_attack" and agent_ip in ("10.0.0.1", "10.0.0.3", "10.0.0.5", "10.0.0.7"):
                flows.append(("10.10.0.92", "10.30.0.30", 17, 61000, 8080, 1400, 6 if agent_ip == "10.0.0.1" else 1, 1 if agent_ip == "10.0.0.1" else 2, 10))
                flows.append(("10.20.0.91", "10.30.0.30", 17, 61001, 8080, 1400, 1, 2, 8))
                util_ratio = 0.92
            elif mode == "crossfire_reroute" and agent_ip in ("10.0.0.5", "10.0.0.6", "10.0.0.7"):
                flows.append(("10.10.0.11", "10.30.0.20", 6, 44100, 443, 1460, 1, 3, 6))
                util_ratio = 0.56 if agent_ip == "10.0.0.6" else 0.48

            # 1. Per-interface monotonic counter samples (distinct source_id = if_idx -> zero sawtooth!)
            for if_idx in ifindices:
                port_scale = 1.0 if if_idx in (1, 2) else 0.35
                d_bytes = int((speed_bps / 8.0) * util_ratio * port_scale)
                d_pkts = max(50, d_bytes // 1100)
                key = (agent_ip, if_idx)
                octets[key] += d_bytes
                pkts[key] += d_pkts
                samples.append(build_counter_sample(ctr_seq[key], if_idx, speed_bps, octets[key], pkts[key], octets[key], pkts[key]))
                ctr_seq[key] += 1

            # 2. Valid RFC 3176 flow samples on unlinked edge port ifindex=99 (so mininet-dashboard Top Flows displays them!)
            for src_ip, dst_ip, proto, sport, dport, plen, in_if, out_if, reps in flows:
                # Edge switches s1/s2 report ingress on edge port 99 so sFlow-RT's mininet-dashboard
                # does not filter them out as internal switch-to-switch links
                in_port = 99 if agent_ip in ("10.0.0.1", "10.0.0.2") else (in_if if in_if in ifindices else ifindices[0])
                out_port = out_if if out_if in ifindices else ifindices[-1]
                for _ in range(reps):
                    sample_pool[agent_ip] += sampling_rate
                    samples.append(build_flow_sample(
                        flow_seq[agent_ip], sample_pool[agent_ip], sampling_rate,
                        src_ip, dst_ip, proto, sport, dport, plen, in_port, out_port,
                    ))
                    flow_seq[agent_ip] += 1

            hdr = struct.pack("!II4sIIII", 5, 1, ip_bytes(agent_ip), 0, dgram_seq[agent_ip], uptime_ms, len(samples))
            dgram_seq[agent_ip] += 1
            datagram = hdr + b"".join(samples)
            try:
                sock.sendto(datagram, (SFLOW_HOST, SFLOW_PORT))
            except Exception:
                pass

        # Exact 1.000s deadline pacing (prevents Nyquist sawtooth aliasing!)
        next_tick += 1.0
        sleep_s = next_tick - time.time()
        if sleep_s > 0:
            time.sleep(sleep_s)
        else:
            next_tick = time.time()


if __name__ == "__main__":
    main()
