#!/usr/bin/env python3
"""
Paper 2 Replication: CFR-RL (2020)
==================================
Source Paper:
  Junjie Zhang, Minghao Ye, Zehua Guo, Chen-Yu Yen, H. Jonathan Chao,
  "CFR-RL: Traffic Engineering with Reinforcement Learning in SDN",
  arXiv:2004.11986v1 (2020) / IEEE JSAC.
  URL: https://arxiv.org/abs/2004.11986v1
  Local PDF: research/papers/08_2020_2004.11986.pdf

Key Mechanisms Replicated:
  1. Selective Critical Flow Rerouting (CFR): Instead of rerouting all flows
     (which causes OpenFlow TCAM exhaustion and TCP packet reordering), default
     flows stay on shortest-path ECMP while an RL policy selects only the Top-K
     Critical Elephant Flows (~10%-21.3% of traffic).
  2. Online Policy-Gradient (REINFORCE) Flow Scoring: Scores active flows by
     [normalized_bitrate, congested_link_exposure, elephant_stability, mice_penalty]
     and updates policy weights to minimize Maximum Link Utilization (MLU).
  3. Min-Max Link Utilization (MLU) Multipath Allocation: Steers selected critical
     elephant flows onto alternate PIE optical trunks (e.g., PIE-KHI -> PIE-LHR -> GW-SUB)
     while preserving latency-sensitive mice flows (gaming, VoIP) on the primary path.

Role in PTCL FlashFiber (2026):
  Defeats Crossfire Link-Flooding Attacks and 4K/8K elephant-flow microbursts on
  PTCL's Karachi PIE <-> Submarine Gateway trunk with minimal OpenFlow TCAM rules.
"""

from dataclasses import dataclass
import math
from typing import Dict, List, Tuple


@dataclass
class ActiveFlow:
    flow_id: str
    src_ip: str
    dst_ip: str
    dst_port: int
    protocol: str
    bitrate_mbps: float
    is_mice: bool  # True for latency-sensitive gaming/VoIP mice flows
    current_path: str  # "primary" or "backup"


@dataclass
class RerouteDecision:
    flow_id: str
    src_ip: str
    dst_ip: str
    dst_port: int
    switch_id: str
    target_path: str
    out_port: int
    bitrate_mbps: float
    policy_score: float
    expected_mlu_before: float
    expected_mlu_after: float


class CFRRLTrafficEngineer:
    """
    Paper 2 (CFR-RL) Reinforcement-Learning Critical Flow Rerouting Engine.
    """

    def __init__(
        self,
        primary_capacity_mbps: float = 200.0,
        backup_capacity_mbps: float = 200.0,
        mlu_trigger: float = 0.70,
        max_reroute_flow_fraction: float = 0.25,
        learning_rate: float = 0.08,
    ):
        self.primary_cap = primary_capacity_mbps
        self.backup_cap = backup_capacity_mbps
        self.mlu_trigger = mlu_trigger
        self.max_reroute_flow_fraction = max_reroute_flow_fraction
        self.lr = learning_rate
        # Policy weights theta: [bitrate_norm, congestion_exposure, is_elephant, mice_guard]
        self.theta = [1.40, 1.10, 0.85, -3.50]
        self.reward_history: List[float] = []

    def _score_flow(self, flow: ActiveFlow, primary_util: float) -> Tuple[float, List[float]]:
        feats = [
            min(1.5, flow.bitrate_mbps / max(self.primary_cap * 0.25, 1.0)),
            max(0.0, primary_util - 0.50),
            0.0 if flow.is_mice else 1.0,
            1.0 if flow.is_mice else 0.0,
        ]
        logit = sum(w * x for w, x in zip(self.theta, feats))
        prob = 1.0 / (1.0 + math.exp(-max(-10.0, min(10.0, logit))))
        return prob, feats

    def optimize_window(
        self,
        flows: List[ActiveFlow],
        primary_load_mbps: float,
        backup_load_mbps: float,
    ) -> Tuple[List[RerouteDecision], float, float]:
        """
        Observes current trunk loads, selects Top-K critical elephant flows via RL policy,
        and reroutes them to minimize Maximum Link Utilization (MLU = max(U_pri, U_bak)).
        """
        u_pri = primary_load_mbps / self.primary_cap
        u_bak = backup_load_mbps / self.backup_cap
        mlu_before = max(u_pri, u_bak)

        if mlu_before <= self.mlu_trigger or not flows:
            return [], mlu_before, mlu_before

        # Candidate flows currently traversing the congested primary trunk
        candidates = [f for f in flows if f.current_path == "primary"]
        scored = []
        for f in candidates:
            prob, feats = self._score_flow(f, u_pri)
            scored.append((prob, feats, f))
        scored.sort(key=lambda item: item[0], reverse=True)

        # CFR-RL Top-K budget: reroute at most max_reroute_flow_fraction of active flows
        max_k = max(1, int(math.ceil(len(flows) * self.max_reroute_flow_fraction)))
        decisions: List[RerouteDecision] = []
        sim_pri = primary_load_mbps
        sim_bak = backup_load_mbps
        selected_feats: List[List[float]] = []

        for prob, feats, flow in scored:
            if len(decisions) >= max_k:
                break
            if flow.is_mice or prob < 0.55:
                continue  # Preserve latency-sensitive mice flows on primary shortest path

            new_pri = max(0.0, sim_pri - flow.bitrate_mbps)
            new_bak = sim_bak + flow.bitrate_mbps
            new_mlu = max(new_pri / self.primary_cap, new_bak / self.backup_cap)
            cur_mlu = max(sim_pri / self.primary_cap, sim_bak / self.backup_cap)

            if new_mlu < cur_mlu:
                sim_pri, sim_bak = new_pri, new_bak
                selected_feats.append(feats)
                decisions.append(
                    RerouteDecision(
                        flow_id=flow.flow_id,
                        src_ip=flow.src_ip,
                        dst_ip=flow.dst_ip,
                        dst_port=flow.dst_port,
                        switch_id="openflow:5",  # PIE-KHI optical core switch (s5)
                        target_path="backup",
                        out_port=2,  # Secondary trunk via PIE-LHR (s6) -> GW-SUB (s7)
                        bitrate_mbps=flow.bitrate_mbps,
                        policy_score=round(prob, 4),
                        expected_mlu_before=round(mlu_before, 4),
                        expected_mlu_after=round(new_mlu, 4),
                    )
                )
                if new_mlu <= self.mlu_trigger:
                    break

        mlu_after = max(sim_pri / self.primary_cap, sim_bak / self.backup_cap)

        # Online REINFORCE policy gradient update
        if selected_feats:
            mlu_gain = mlu_before - mlu_after
            tcam_penalty = 0.05 * (len(decisions) / max(len(flows), 1))
            reward = mlu_gain - tcam_penalty
            self.reward_history.append(round(reward, 4))
            for feats in selected_feats:
                for i in range(len(self.theta)):
                    self.theta[i] = round(self.theta[i] + self.lr * reward * feats[i], 4)

        return decisions, round(mlu_before, 4), round(mlu_after, 4)
