#!/usr/bin/env python3
"""
Paper 1 Replication: XAI-SDN (2026)
===================================
Source Paper:
  Adeel Ahmad, Ali Akarma, Ahmad Ali, Hammad Muneer, Toqeer Ali Syed,
  "XAI-SDN: An Explainable Entropy-Guided Machine Learning Framework for Real-Time
  DDoS Detection in Software Defined Networks", arXiv:2609.05701v1 (2026).
  URL: https://arxiv.org/abs/2609.05701v1
  Local PDF: research/papers/02_2026_2609.05701.pdf

Key Mechanisms Replicated:
  1. O(1) Rolling 8-Metric Shannon Entropy Tracker over sliding flow windows:
     (src_ip, dst_ip, src_port, dst_port, protocol, pkt_size, iat_bucket, flow_flags)
  2. Lightweight Entropy-Guided Random Forest Classifier for real-time SDN gating
     (classifies: BENIGN, GPON_UPSTREAM_FLOOD, VOLUMETRIC_DDOS, CROSSFIRE_LFA).
  3. Explainable Tree-Path Feature Attribution (SHAP-style contribution scores) so
     NOC operators receive human-readable justification for every OpenFlow DROP/METER rule.

Role in PTCL FlashFiber (2026):
  Deployed at GPON OLT (s1, s2) and Metro BNG (s3, s4) telemetry feeds to stop
  compromised 250 Mbps - 1 Gbps ONT botnets from saturating shared 1.244 Gbps
  GPON upstream splitters without collateral blocking of legitimate fiber users.
"""

from collections import Counter, deque
from dataclasses import dataclass, field
import math
import random
from typing import Dict, List, Tuple


ENTROPY_KEYS = (
    "src_ip",
    "dst_ip",
    "src_port",
    "dst_port",
    "protocol",
    "pkt_size_bucket",
    "iat_bucket",
    "flow_flags",
)


@dataclass
class FlowSample:
    src_ip: str
    dst_ip: str
    src_port: int
    dst_port: int
    protocol: str
    pkt_size: int
    iat_ms: float
    flow_flags: str
    bitrate_mbps: float
    pps: float
    ingress_switch: str
    flow_class: str = "benign"  # ground-truth tag used only by evaluation harness


@dataclass
class SecurityAlert:
    src_ip: str
    dst_ip: str
    dst_port: int
    ingress_switch: str
    predicted_class: str
    confidence: float
    action: str  # "DROP" or "METER"
    attributions: Dict[str, float] = field(default_factory=dict)
    reason: str = ""


class RollingEntropyTracker:
    """
    O(1) incremental Shannon entropy tracker over a fixed sliding window W.
    Maintains running sum S = sum(c_i * log2(c_i)) per feature so each update
    takes O(1) arithmetic operations: H = log2(N) - S / N.
    """

    def __init__(self, window_size: int = 256):
        self.window_size = window_size
        self.windows: Dict[str, deque] = {k: deque() for k in ENTROPY_KEYS}
        self.counts: Dict[str, Counter] = {k: Counter() for k in ENTROPY_KEYS}
        self.clogc: Dict[str, float] = {k: 0.0 for k in ENTROPY_KEYS}

    @staticmethod
    def _c_log2_c(c: int) -> float:
        return c * math.log2(c) if c > 0 else 0.0

    def _update_key(self, key: str, value) -> None:
        win = self.windows[key]
        cnt = self.counts[key]
        if len(win) >= self.window_size:
            old = win.popleft()
            old_c = cnt[old]
            self.clogc[key] -= self._c_log2_c(old_c)
            if old_c <= 1:
                del cnt[old]
            else:
                cnt[old] = old_c - 1
                self.clogc[key] += self._c_log2_c(old_c - 1)

        win.append(value)
        new_c = cnt[value]
        self.clogc[key] -= self._c_log2_c(new_c)
        cnt[value] = new_c + 1
        self.clogc[key] += self._c_log2_c(new_c + 1)

    def ingest(self, sample: FlowSample) -> None:
        pkt_bucket = (sample.pkt_size // 128) * 128
        iat_bucket = 0 if sample.iat_ms < 0.5 else (1 if sample.iat_ms < 5.0 else (2 if sample.iat_ms < 25.0 else 3))
        values = {
            "src_ip": sample.src_ip,
            "dst_ip": sample.dst_ip,
            "src_port": sample.src_port,
            "dst_port": sample.dst_port,
            "protocol": sample.protocol,
            "pkt_size_bucket": pkt_bucket,
            "iat_bucket": iat_bucket,
            "flow_flags": sample.flow_flags,
        }
        for k, v in values.items():
            self._update_key(k, v)

    def get_8_entropies(self) -> Dict[str, float]:
        ent = {}
        for k in ENTROPY_KEYS:
            n = len(self.windows[k])
            if n <= 1:
                ent[f"H_{k}"] = 0.0
            else:
                h = math.log2(n) - (self.clogc[k] / n)
                ent[f"H_{k}"] = max(0.0, round(h, 4))
        return ent


class _TreeNode:
    def __init__(self, feature=None, threshold=None, left=None, right=None, probs=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.probs = probs or {}


class ExplainableRandomForest:
    """
    Lightweight pure-Python Random Forest with TreeSHAP-style path attribution.
    Computes per-feature marginal probability shifts along each root-to-leaf path.
    """

    def __init__(self, n_trees: int = 15, max_depth: int = 4, seed: int = 42):
        self.n_trees = n_trees
        self.max_depth = max_depth
        self.rng = random.Random(seed)
        self.trees: List[_TreeNode] = []
        self.classes: List[str] = []
        self.feature_names: List[str] = []

    @staticmethod
    def _gini(labels: List[str]) -> float:
        n = len(labels)
        if n == 0:
            return 0.0
        cnt = Counter(labels)
        return 1.0 - sum((c / n) ** 2 for c in cnt.values())

    def _probs(self, labels: List[str]) -> Dict[str, float]:
        n = max(len(labels), 1)
        cnt = Counter(labels)
        return {cls: cnt.get(cls, 0) / n for cls in self.classes}

    def _build_tree(self, rows: List[Dict[str, float]], labels: List[str], depth: int) -> _TreeNode:
        probs = self._probs(labels)
        if depth >= self.max_depth or len(set(labels)) == 1 or len(rows) < 6:
            return _TreeNode(probs=probs)

        k_feats = max(2, int(math.sqrt(len(self.feature_names))))
        cand_feats = self.rng.sample(self.feature_names, k_feats)
        best_gain = 0.0
        best_split = None
        parent_gini = self._gini(labels)
        n = len(rows)

        for feat in cand_feats:
            vals = sorted({r[feat] for r in rows})
            if len(vals) < 2:
                continue
            step = max(1, len(vals) // 6)
            for i in range(0, len(vals) - 1, step):
                thr = 0.5 * (vals[i] + vals[i + 1])
                l_idx = [j for j, r in enumerate(rows) if r[feat] <= thr]
                r_idx = [j for j, r in enumerate(rows) if r[feat] > thr]
                if not l_idx or not r_idx:
                    continue
                g = (len(l_idx) / n) * self._gini([labels[j] for j in l_idx]) + (len(r_idx) / n) * self._gini([labels[j] for j in r_idx])
                gain = parent_gini - g
                if gain > best_gain:
                    best_gain = gain
                    best_split = (feat, thr, l_idx, r_idx)

        if not best_split:
            return _TreeNode(probs=probs)

        feat, thr, l_idx, r_idx = best_split
        left = self._build_tree([rows[j] for j in l_idx], [labels[j] for j in l_idx], depth + 1)
        right = self._build_tree([rows[j] for j in r_idx], [labels[j] for j in r_idx], depth + 1)
        return _TreeNode(feature=feat, threshold=thr, left=left, right=right, probs=probs)

    def fit(self, rows: List[Dict[str, float]], labels: List[str]) -> None:
        self.classes = sorted(set(labels))
        self.feature_names = sorted(rows[0].keys())
        self.trees = []
        n = len(rows)
        for _ in range(self.n_trees):
            sample_idx = [self.rng.randrange(n) for _ in range(n)]
            b_rows = [rows[i] for i in sample_idx]
            b_labels = [labels[i] for i in sample_idx]
            self.trees.append(self._build_tree(b_rows, b_labels, 0))

    def predict_with_explanation(self, feat_row: Dict[str, float]) -> Tuple[str, float, Dict[str, float]]:
        agg_probs = {c: 0.0 for c in self.classes}
        path_contribs = {c: Counter() for c in self.classes}

        for tree in self.trees:
            node = tree
            while node.feature is not None:
                prev_probs = node.probs
                nxt = node.left if feat_row[node.feature] <= node.threshold else node.right
                for c in self.classes:
                    path_contribs[c][node.feature] += (nxt.probs.get(c, 0.0) - prev_probs.get(c, 0.0)) / self.n_trees
                node = nxt
            for c in self.classes:
                agg_probs[c] += node.probs.get(c, 0.0) / self.n_trees

        pred_class = max(agg_probs, key=agg_probs.get)
        conf = round(agg_probs[pred_class], 4)
        top_attr = {
            k: round(v, 4)
            for k, v in sorted(path_contribs[pred_class].items(), key=lambda kv: abs(kv[1]), reverse=True)[:4]
            if abs(v) > 0.001
        }
        return pred_class, conf, top_attr


class XAISDNDetector:
    """
    Paper 1 (XAI-SDN) SDN Security Module.
    Combines O(1) 8-metric Shannon entropy with Explainable Random Forest classification
    to emit surgical OpenFlow 1.3 DROP/METER control actions with NOC attributions.
    """

    def __init__(self, window_size: int = 256):
        self.tracker = RollingEntropyTracker(window_size=window_size)
        self.rf = ExplainableRandomForest(n_trees=15, max_depth=4, seed=2026)
        self._fit_flashfiber_training_set()

    def _fit_flashfiber_training_set(self) -> None:
        """Trains the lightweight RF on realistic PTCL FlashFiber entropy + flow signatures."""
        rng = random.Random(2026)
        rows, labels = [], []
        for _ in range(90):
            # Benign FlashFiber mix (gaming mice + 4K streaming + web)
            rows.append({
                "H_src_ip": rng.uniform(1.8, 3.2),
                "H_dst_ip": rng.uniform(1.6, 3.0),
                "H_dst_port": rng.uniform(1.5, 3.0),
                "H_pkt_size_bucket": rng.uniform(1.2, 2.6),
                "H_iat_bucket": rng.uniform(1.0, 2.0),
                "bitrate_mbps": rng.uniform(0.5, 45.0),
                "pps": rng.uniform(30.0, 4200.0),
                "is_udp": rng.choice([0.0, 1.0]),
            })
            labels.append("BENIGN")

        for _ in range(70):
            # GPON Upstream Flood: single compromised 1G ONT hammering upstream with fixed UDP packets
            rows.append({
                "H_src_ip": rng.uniform(0.0, 0.9),
                "H_dst_ip": rng.uniform(0.0, 0.8),
                "H_dst_port": rng.uniform(0.0, 0.6),
                "H_pkt_size_bucket": rng.uniform(0.0, 0.5),
                "H_iat_bucket": rng.uniform(0.0, 0.5),
                "bitrate_mbps": rng.uniform(55.0, 120.0),
                "pps": rng.uniform(5000.0, 14000.0),
                "is_udp": 1.0,
            })
            labels.append("GPON_UPSTREAM_FLOOD")

        for _ in range(70):
            # Crossfire / Carpet-Bombing LFA: multiple bots -> decoy subnet, low dst_port & pkt_size entropy
            rows.append({
                "H_src_ip": rng.uniform(0.8, 2.1),
                "H_dst_ip": rng.uniform(0.1, 1.1),
                "H_dst_port": rng.uniform(0.0, 0.7),
                "H_pkt_size_bucket": rng.uniform(0.0, 0.5),
                "H_iat_bucket": rng.uniform(0.0, 0.6),
                "bitrate_mbps": rng.uniform(35.0, 95.0),
                "pps": rng.uniform(3200.0, 9500.0),
                "is_udp": 1.0,
            })
            labels.append("CROSSFIRE_LFA")

        self.rf.fit(rows, labels)

    def analyze_flows(self, flow_samples: List[FlowSample]) -> Tuple[List[SecurityAlert], Dict[str, float]]:
        for s in flow_samples:
            self.tracker.ingest(s)
        global_ent = self.tracker.get_8_entropies()

        alerts: List[SecurityAlert] = []
        # Evaluate per-flow with local + global entropy context
        for s in flow_samples:
            # Estimate flow-specific concentration impact on entropy
            flood_factor = min(1.0, s.pps / 6000.0) if s.protocol == "UDP" else 0.0
            feat = {
                "H_src_ip": max(0.0, global_ent["H_src_ip"] * (1.0 - 0.65 * flood_factor)),
                "H_dst_ip": max(0.0, global_ent["H_dst_ip"] * (1.0 - 0.70 * flood_factor)),
                "H_dst_port": max(0.0, global_ent["H_dst_port"] * (1.0 - 0.80 * flood_factor)),
                "H_pkt_size_bucket": max(0.0, global_ent["H_pkt_size_bucket"] * (1.0 - 0.75 * flood_factor)),
                "H_iat_bucket": max(0.0, global_ent["H_iat_bucket"] * (1.0 - 0.75 * flood_factor)),
                "bitrate_mbps": s.bitrate_mbps,
                "pps": s.pps,
                "is_udp": 1.0 if s.protocol.upper() == "UDP" else 0.0,
            }
            pred, conf, attr = self.rf.predict_with_explanation(feat)
            if pred != "BENIGN" and conf >= 0.60:
                action = "DROP" if (pred == "GPON_UPSTREAM_FLOOD" or conf >= 0.75) else "METER"
                top_str = ", ".join(f"{k}={v:+.3f}" for k, v in list(attr.items())[:3])
                alerts.append(
                    SecurityAlert(
                        src_ip=s.src_ip,
                        dst_ip=s.dst_ip,
                        dst_port=s.dst_port,
                        ingress_switch=s.ingress_switch,
                        predicted_class=pred,
                        confidence=conf,
                        action=action,
                        attributions=attr,
                        reason=f"XAI-SDN {pred} (conf={conf:.2f}) driven by [{top_str}]",
                    )
                )
        return alerts, global_ent
