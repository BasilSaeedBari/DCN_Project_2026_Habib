#!/usr/bin/env python3
"""
PTCL FlashFiber (2026) Intelligent SDN Orchestrator
===================================================
Course: Data Communication and Networking (DCN) - Fall 2026, Habib University

Implements the required 6-stage SDN pipeline:
  Mininet Topology (ptcl_flashfiber_topo.py)
    -> OpenFlow 1.3 Switches (OVS s1..s7, Tables 0..3)
    -> External SDN Controller (OpenDaylight RESTCONF + OVS fallback)
    -> SDN Application / Monitoring Logic (sFlow-RT + Paper 1 XAI-SDN + Paper 2 CFR-RL)
    -> Network Control Action (DROP / METER / REROUTE Flow-Mods)
    -> Performance Evaluation (evaluation/flashfiber_simulator.py)

Replicated Academic Papers Integrated:
  - Paper 1: XAI-SDN (Ahmad et al., 2026, arXiv:2609.05701v1)
  - Paper 2: CFR-RL (Zhang et al., 2020, arXiv:2004.11986v1)
"""

import argparse
from dataclasses import dataclass, field
import subprocess
import time
from typing import Dict, List
import requests
from requests.auth import HTTPBasicAuth

from controller.papers.paper1_xai_sdn import FlowSample, SecurityAlert, XAISDNDetector
from controller.papers.paper2_cfr_rl import ActiveFlow, CFRRLTrafficEngineer, RerouteDecision


@dataclass
class ControlAction:
    action_type: str  # "DROP", "METER", "REROUTE"
    switch_id: str
    table_id: int
    priority: int
    match: Dict[str, object]
    instruction: str
    reason: str
    attribution: Dict[str, float] = field(default_factory=dict)


class PTCLFlashFiberOrchestrator:
    def __init__(
        self,
        odl_ip: str = "127.0.0.1",
        odl_port: int = 8181,
        sflow_ip: str = "127.0.0.1",
        sflow_port: int = 8008,
        use_ovs_direct: bool = False,
        enable_xai_sdn: bool = True,
        enable_cfr_rl: bool = True,
        dry_run: bool = False,
    ):
        self.odl_ip = odl_ip
        self.odl_port = odl_port
        self.sflow_ip = sflow_ip
        self.sflow_port = sflow_port
        self.use_ovs_direct = use_ovs_direct
        self.enable_xai_sdn = enable_xai_sdn
        self.enable_cfr_rl = enable_cfr_rl
        self.dry_run = dry_run

        self.odl_auth = HTTPBasicAuth("admin", "admin")
        self.odl_base_url = f"http://{self.odl_ip}:{self.odl_port}/restconf/config/opendaylight-inventory:nodes"
        self.sflow_base_url = f"http://{self.sflow_ip}:{self.sflow_port}"

        # Paper 1 & Paper 2 Engines
        self.xai_detector = XAISDNDetector(window_size=256)
        self.cfr_rl = CFRRLTrafficEngineer(
            primary_capacity_mbps=200.0,
            backup_capacity_mbps=200.0,
            mlu_trigger=0.70,
            max_reroute_flow_fraction=0.25,
        )
        self.installed_rules: Dict[str, ControlAction] = {}
        self.audit_log: List[str] = []

    def push_odl_flow(self, action: ControlAction, flow_id: str) -> bool:
        """Pushes an OpenFlow 1.3 flow-mod to OpenDaylight RESTCONF with OVS fallback."""
        self.installed_rules[flow_id] = action
        self.audit_log.append(
            f"[{action.action_type}] {action.switch_id} T{action.table_id} prio={action.priority} | {action.reason}"
        )
        if self.dry_run:
            return True

        flow_dict = {
            "id": flow_id,
            "flow-name": flow_id,
            "table_id": action.table_id,
            "priority": action.priority,
            "hard-timeout": 60,
            "idle-timeout": 30,
            "match": action.match,
            "instructions": {
                "instruction": [
                    {"order": 0, "apply-actions": {"action": [{"order": 0, "drop-action": {}}]} if action.action_type == "DROP" else {}}
                ]
            },
        }
        if self.use_ovs_direct:
            return self._push_ovs_rule(action)

        url = f"{self.odl_base_url}/node/{action.switch_id}/table/{action.table_id}/flow/{flow_id}"
        try:
            resp = requests.put(
                url,
                headers={"Content-Type": "application/json", "Accept": "application/json"},
                auth=self.odl_auth,
                json={"flow-node-inventory:flow": [flow_dict]},
                timeout=2.5,
            )
            if resp.status_code in (200, 201):
                return True
        except Exception:
            pass
        return self._push_ovs_rule(action)

    def _push_ovs_rule(self, action: ControlAction) -> bool:
        sw_num = action.switch_id.replace("openflow:", "").lstrip("0") or "1"
        sw = f"s{sw_num}"
        match_parts = [f"table={action.table_id}", f"priority={action.priority}"]
        if "nw_src" in action.match:
            match_parts.append(f"ip,nw_src={action.match['nw_src']}")
        if "nw_dst" in action.match:
            match_parts.append(f"nw_dst={action.match['nw_dst']}")
        if "tp_dst" in action.match:
            proto = str(action.match.get("proto", "udp")).lower()
            match_parts.append(f"{proto},tp_dst={action.match['tp_dst']}")
        match_parts.append(f"actions={action.instruction}")
        cmd = ["ovs-ofctl", "-O", "OpenFlow13", "add-flow", sw, ",".join(match_parts)]
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            return True
        except Exception:
            return False

    def process_telemetry_window(
        self,
        flow_samples: List[FlowSample],
        active_flows: List[ActiveFlow],
        primary_load_mbps: float,
        backup_load_mbps: float,
    ) -> Dict[str, object]:
        """
        Executes one closed-loop control cycle:
          1. Paper 1 (XAI-SDN): O(1) 8-Entropy + RF + SHAP Attribution -> Table 1 DROP/METER
          2. Paper 2 (CFR-RL): RL Top-K Critical Elephant Selection -> Table 2 REROUTE
        """
        actions: List[ControlAction] = []
        alerts: List[SecurityAlert] = []
        reroutes: List[RerouteDecision] = []
        entropies: Dict[str, float] = {}

        # Stage A: Paper 1 (XAI-SDN) Security Gating
        blocked_keys = set()
        metered_keys = set()
        if self.enable_xai_sdn:
            alerts, entropies = self.xai_detector.analyze_flows(flow_samples)
            for idx, alert in enumerate(alerts):
                key = (alert.src_ip, alert.dst_ip, alert.dst_port)
                if alert.action == "DROP":
                    blocked_keys.add(key)
                    instr = "drop"
                else:
                    metered_keys.add(key)
                    instr = "meter:1,goto_table:2"
                act = ControlAction(
                    action_type=alert.action,
                    switch_id=alert.ingress_switch,
                    table_id=1,
                    priority=500,
                    match={"nw_src": alert.src_ip, "nw_dst": alert.dst_ip, "tp_dst": alert.dst_port, "proto": "udp"},
                    instruction=instr,
                    reason=alert.reason,
                    attribution=alert.attributions,
                )
                actions.append(act)
                self.push_odl_flow(act, f"xai_{alert.predicted_class.lower()}_{idx}")

        # Adjust post-security primary trunk load before Paper 2 (CFR-RL)
        residual_flows = []
        adj_primary = primary_load_mbps
        for f in active_flows:
            key = (f.src_ip, f.dst_ip, f.dst_port)
            if key in blocked_keys:
                if f.current_path == "primary":
                    adj_primary = max(0.0, adj_primary - f.bitrate_mbps)
                continue
            if key in metered_keys:
                # Meter throttles suspicious Crossfire flood to 15% of rate
                throttled = f.bitrate_mbps * 0.15
                if f.current_path == "primary":
                    adj_primary = max(0.0, adj_primary - (f.bitrate_mbps - throttled))
                f = ActiveFlow(
                    flow_id=f.flow_id,
                    src_ip=f.src_ip,
                    dst_ip=f.dst_ip,
                    dst_port=f.dst_port,
                    protocol=f.protocol,
                    bitrate_mbps=throttled,
                    is_mice=f.is_mice,
                    current_path=f.current_path,
                )
            residual_flows.append(f)

        # Stage B: Paper 2 (CFR-RL) Critical Elephant Flow Rerouting
        mlu_before = max(adj_primary / self.cfr_rl.primary_cap, backup_load_mbps / self.cfr_rl.backup_cap)
        mlu_after = mlu_before
        if self.enable_cfr_rl:
            reroutes, mlu_before, mlu_after = self.cfr_rl.optimize_window(
                residual_flows, adj_primary, backup_load_mbps
            )
            for idx, dec in enumerate(reroutes):
                act = ControlAction(
                    action_type="REROUTE",
                    switch_id=dec.switch_id,
                    table_id=2,
                    priority=300,
                    match={"nw_src": dec.src_ip, "nw_dst": dec.dst_ip, "tp_dst": dec.dst_port, "proto": "tcp"},
                    instruction=f"output:{dec.out_port}",
                    reason=(
                        f"CFR-RL selected critical elephant {dec.flow_id} ({dec.bitrate_mbps:.1f} Mbps, "
                        f"policy={dec.policy_score:.2f}) -> MLU {dec.expected_mlu_before:.2f} -> {dec.expected_mlu_after:.2f}"
                    ),
                )
                actions.append(act)
                self.push_odl_flow(act, f"cfr_rl_{dec.flow_id}_{idx}")

        return {
            "alerts": alerts,
            "reroutes": reroutes,
            "actions": actions,
            "entropies": entropies,
            "blocked_keys": blocked_keys,
            "metered_keys": metered_keys,
            "mlu_before": round(mlu_before, 4),
            "mlu_after": round(mlu_after, 4),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PTCL FlashFiber 2026 SDN Orchestrator")
    parser.add_argument("--odl-ip", default="127.0.0.1")
    parser.add_argument("--sflow-ip", default="127.0.0.1")
    parser.add_argument("--ovs-direct", action="store_true")
    args = parser.parse_args()
    orch = PTCLFlashFiberOrchestrator(odl_ip=args.odl_ip, sflow_ip=args.sflow_ip, use_ovs_direct=args.ovs_direct)
    print(f"[READY] PTCL FlashFiber SDN Orchestrator initialized (XAI-SDN + CFR-RL) -> ODL {args.odl_ip}")
