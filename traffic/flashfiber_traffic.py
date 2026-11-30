#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) High-Speed Traffic & Modern Attack Generator
Generates modern fiber-era traffic profiles for Mininet hosts:
1. Low-latency mice flows: Competitive Gaming (UDP 27015) & VoIP/Telehealth (UDP 5060)
2. High-bitrate elephant flows: 4K/8K Streaming & Cloud Backup (TCP 443/8080)
3. Attack A (GPON Upstream Flood): Compromised 1 Gbps ONT saturating shared 1.244 Gbps OLT upstream
4. Attack B (Crossfire / Carpet-Bombing LFA): Coordinated multi-ONT flows targeting PIE-KHI <-> GW-SUB
"""

import argparse
import os
import socket
import time


def run_gaming_mice_client(target_ip: str, port: int = 27015, duration: int = 30):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(0.5)
    end = time.time() + duration
    seq, ok, lost, rtts = 0, 0, 0, []
    while time.time() < end:
        seq += 1
        t0 = time.time()
        payload = f"MICE:{seq}:{t0}".encode().ljust(120, b"x")
        try:
            sock.sendto(payload, (target_ip, port))
            sock.recvfrom(256)
            rtts.append((time.time() - t0) * 1000.0)
            ok += 1
        except socket.timeout:
            lost += 1
        time.sleep(1.0 / 64.0)
    avg_rtt = sum(rtts) / len(rtts) if rtts else 0.0
    print(f"[GAMING-MICE] sent={seq} ok={ok} lost={lost} avg_rtt={avg_rtt:.2f}ms")


def run_gpon_upstream_flood(target_ip: str, port: int = 27015, mbps: float = 95.0, duration: int = 20):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    payload = os.urandom(1400)
    pps = int((mbps * 1_000_000) / (1400 * 8))
    interval = 1.0 / max(pps, 1)
    end = time.time() + duration
    sent = 0
    while time.time() < end:
        sock.sendto(payload, (target_ip, port))
        sent += 1
        if interval > 0.0001:
            time.sleep(interval)
    print(f"[GPON-FLOOD] target={target_ip}:{port} rate~{mbps}Mbps packets={sent}")


def run_crossfire_lfa(decoy_ip: str, port: int = 8080, mbps: float = 80.0, duration: int = 20):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    payload = os.urandom(1400)
    pps = int((mbps * 1_000_000) / (1400 * 8))
    interval = 1.0 / max(pps, 1)
    end = time.time() + duration
    sent = 0
    while time.time() < end:
        sock.sendto(payload, (decoy_ip, port))
        sent += 1
        if interval > 0.0001:
            time.sleep(interval)
    print(f"[CROSSFIRE-LFA] decoy={decoy_ip}:{port} rate~{mbps}Mbps packets={sent}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PTCL FlashFiber Traffic Generator")
    parser.add_argument("--mode", choices=["gaming", "gpon_flood", "crossfire"], required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--port", type=int, default=27015)
    parser.add_argument("--mbps", type=float, default=90.0)
    parser.add_argument("--duration", type=int, default=20)
    args = parser.parse_args()

    if args.mode == "gaming":
        run_gaming_mice_client(args.target, args.port, args.duration)
    elif args.mode == "gpon_flood":
        run_gpon_upstream_flood(args.target, args.port, args.mbps, args.duration)
    elif args.mode == "crossfire":
        run_crossfire_lfa(args.target, args.port, args.mbps, args.duration)
