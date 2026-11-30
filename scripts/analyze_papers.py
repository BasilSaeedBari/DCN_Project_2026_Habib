#!/usr/bin/env python3
"""
Automated PDF Text & Structured Signal Extractor for 50+ SDN/DCN Papers (2020-2026).
Reads research/papers_metadata.json and each local PDF in research/papers/,
extracts key sections (abstract, methodology, conclusion/results, SDN controllers,
emulators, protocols, metrics, and quantitative highlights), and writes
research/papers_extracted.json.
"""

import json
import re
from pathlib import Path
from pypdf import PdfReader

META_PATH = Path("research/papers_metadata.json")
OUT_PATH = Path("research/papers_extracted.json")

CONTROLLERS = ["OpenDaylight", "ODL", "ONOS", "Ryu", "POX", "Floodlight", "Faucet", "P4Runtime", "Bmv2", "Stratum"]
EMULATORS = ["Mininet", "ns-3", "NS-3", "GNS3", "Packet Tracer", "Containernet", "MaxiNet", "OMNeT++", "Open vSwitch", "OVS"]
PROTOCOLS_TOOLS = ["OpenFlow", "sFlow", "NetFlow", "INT", "P4", "eBPF", "XDP", "GPON", "XGS-PON", "RESTCONF", "gRPC", "BGP", "OSPF", "MPTCP", "QUIC"]
TECHNIQUES = [
    "entropy", "Shannon", "CUSUM", "sketch", "Count-Min", "deep reinforcement learning", "DRL",
    "reinforcement learning", "random forest", "LSTM", "CNN", "GNN", "graph neural", "autoencoder",
    "SVM", "k-means", "elephant flow", "mice flow", "ECMP", "queue", "QoS", "rate limiting",
    "micro-segmentation", "zero trust", "intent", "digital twin", "federated learning", "moving target defense",
    "Crossfire", "link flooding", "LFA", "bufferbloat", "AQM", "CoDel", "PIE", "anycast", "load balancing"
]


def extract_pdf_text(pdf_path: Path, max_pages: int = 12):
    try:
        reader = PdfReader(str(pdf_path))
        num_pages = len(reader.pages)
        pages_text = []
        # Read first 6 pages + last 3 pages (intro, methodology, evaluation, conclusion)
        indices = list(range(min(6, num_pages)))
        for idx in range(max(6, num_pages - 3), num_pages):
            if idx not in indices:
                indices.append(idx)
        for idx in indices[:max_pages]:
            txt = reader.pages[idx].extract_text() or ""
            pages_text.append(txt)
        full_sample = "\n".join(pages_text)
        return num_pages, full_sample
    except Exception as e:
        return 0, f"[PDF_EXTRACT_ERROR: {e}]"


def find_matches(text: str, vocab: list[str]) -> list[str]:
    found = []
    lower = text.lower()
    for item in vocab:
        pattern = r"\b" + re.escape(item.lower()) + r"\b"
        if re.search(pattern, lower):
            found.append(item)
    return found


def extract_quantitative_findings(text: str) -> list[str]:
    """Pull up to 3 sentences containing quantitative metrics (%, ms, Gbps, F1, accuracy, reduction)."""
    clean = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?])\s+", clean)
    metric_re = re.compile(
        r"(\b\d+(?:\.\d+)?\s*%|\b\d+(?:\.\d+)?\s*(?:ms|Gbps|Mbps|pps|fps)\b|accuracy|precision|recall|F1|latency|throughput|packet loss|false positive|reduction|outperforms)",
        re.IGNORECASE,
    )
    findings = []
    for s in sentences:
        if 45 <= len(s) <= 280 and metric_re.search(s):
            if any(w in s.lower() for w in ["we ", "our ", "results", "achieve", "reduc", "improv", "detect", "evaluat", "experiment", "outperform", "show", "demonstrat"]):
                findings.append(s.strip())
                if len(findings) >= 3:
                    break
    return findings


def main():
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    papers = meta["papers"]
    extracted = []

    for idx, p in enumerate(papers, 1):
        pdf_path = Path(p["local_pdf"])
        num_pages, sample_text = extract_pdf_text(pdf_path)
        combined = p["title"] + "\n" + p["abstract"] + "\n" + sample_text

        controllers = find_matches(combined, CONTROLLERS)
        emulators = find_matches(combined, EMULATORS)
        protocols = find_matches(combined, PROTOCOLS_TOOLS)
        techniques = find_matches(combined, TECHNIQUES)
        quant_findings = extract_quantitative_findings(p["abstract"] + " " + sample_text)

        entry = {
            **p,
            "paper_num": idx,
            "num_pages": num_pages,
            "controllers": controllers,
            "emulators": emulators,
            "protocols_tools": protocols,
            "techniques": techniques,
            "quantitative_findings": quant_findings,
        }
        extracted.append(entry)
        print(f"[{idx:02d}/{len(papers)}] {p['year']} | {p['domain'][:22]:22s} | {num_pages:2d}p | ctrl={controllers[:2]} | {p['title'][:55]}")

    OUT_PATH.write_text(json.dumps({
        "total_papers": len(extracted),
        "domains": meta["domains"],
        "year_range": meta["year_range"],
        "papers": extracted,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved extracted analysis for {len(extracted)} papers to {OUT_PATH}")


if __name__ == "__main__":
    main()
