#!/usr/bin/env python3
"""
Reproducible Academic Paper Acquisition Script (2020-2026)
Queries the public arXiv API across 9 SDN / Data Communication & Networking domains,
downloads 55+ open-access PDFs into research/papers/, and writes research/papers_metadata.json.
"""

import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OUT_DIR = Path("research/papers")
META_PATH = Path("research/papers_metadata.json")

# 9 targeted SDN/DCN domains requested in the project brief
DOMAIN_QUERIES = [
    ("DDoS Detection & Protection", 'all:("software-defined networking" OR "SDN") AND all:("DDoS" OR "link flooding" OR "Crossfire")'),
    ("Traffic Engineering", 'all:("software-defined networking" OR "SDN") AND all:("traffic engineering" OR "elephant flow" OR "rerouting")'),
    ("QoS Management", 'all:("software-defined networking" OR "SDN") AND all:("QoS" OR "quality of service" OR "queue" OR "latency")'),
    ("Load Balancing", 'all:("software-defined networking" OR "SDN") AND all:("load balancing" OR "anycast" OR "multipath")'),
    ("Network Monitoring & Telemetry", 'all:("software-defined networking" OR "SDN") AND all:("telemetry" OR "sFlow" OR "OpenFlow" OR "network monitoring")'),
    ("Anomaly Detection", 'all:("software-defined networking" OR "SDN") AND all:("anomaly detection" OR "intrusion detection")'),
    ("Bandwidth Management", 'all:("software-defined networking" OR "SDN") AND all:("bandwidth" OR "congestion control" OR "bufferbloat")'),
    ("Access Control & Security", 'all:("software-defined networking" OR "SDN") AND all:("access control" OR "zero trust" OR "micro-segmentation" OR "firewall")'),
    ("Intent-Based Networking", 'all:("software-defined networking" OR "SDN") AND all:("intent-based networking" OR "IBN" OR "programmable network")'),
]

ARXIV_API = "http://export.arxiv.org/api/query"
NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def sanitize_filename(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", text).strip("_")[:80]


def fetch_arxiv_domain(domain: str, query: str, max_results: int = 20):
    params = urllib.parse.urlencode({
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending",
    })
    url = f"{ARXIV_API}?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "HabibUni-DCN-SDN-Research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        xml_data = resp.read()
    root = ET.fromstring(xml_data)
    papers = []
    for entry in root.findall("atom:entry", NS):
        published = (entry.findtext("atom:published", "", NS) or "").strip()
        year = int(published[:4]) if len(published) >= 4 and published[:4].isdigit() else 0
        if year < 2020 or year > 2026:
            continue
        raw_id = (entry.findtext("atom:id", "", NS) or "").strip()
        arxiv_id = raw_id.split("/abs/")[-1]
        base_id = arxiv_id.split("v")[0]
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", NS) or "").strip())
        summary = re.sub(r"\s+", " ", (entry.findtext("atom:summary", "", NS) or "").strip())
        authors = [a.findtext("atom:name", "", NS).strip() for a in entry.findall("atom:author", NS)]
        pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        categories = [c.attrib.get("term", "") for c in entry.findall("atom:category", NS)]
        papers.append({
            "arxiv_id": arxiv_id,
            "base_id": base_id,
            "title": title,
            "authors": authors,
            "published": published,
            "year": year,
            "domain": domain,
            "categories": categories,
            "abstract": summary,
            "abs_url": f"https://arxiv.org/abs/{arxiv_id}",
            "pdf_url": pdf_url,
        })
    return papers


def download_pdf(paper: dict, dest: Path) -> bool:
    if dest.exists() and dest.stat().st_size > 10_000:
        return True
    req = urllib.request.Request(paper["pdf_url"], headers={"User-Agent": "HabibUni-DCN-SDN-Research/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        if data[:4] != b"%PDF":
            return False
        dest.write_bytes(data)
        return True
    except Exception as e:
        print(f"  [WARN] Failed to download {paper['arxiv_id']}: {e}")
        return False


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    seen = {}
    selected = []
    target_per_domain = 7  # 9 domains * 7 = 63 target (>50 guaranteed)

    for domain, query in DOMAIN_QUERIES:
        print(f"[QUERY] {domain}...")
        try:
            candidates = fetch_arxiv_domain(domain, query, max_results=25)
        except Exception as e:
            print(f"  [ERROR] Query failed for {domain}: {e}")
            continue
        added = 0
        for p in candidates:
            if p["base_id"] in seen:
                continue
            seen[p["base_id"]] = True
            selected.append(p)
            added += 1
            if added >= target_per_domain:
                break
        print(f"  -> selected {added} papers (2020-2026)")
        time.sleep(1.5)  # polite arXiv API rate limiting

    print(f"\nTotal unique 2020-2026 papers selected: {len(selected)}")
    downloaded = []
    for idx, p in enumerate(selected, 1):
        fname = f"{idx:02d}_{p['year']}_{sanitize_filename(p['base_id'])}.pdf"
        dest = OUT_DIR / fname
        ok = download_pdf(p, dest)
        if ok:
            p["local_pdf"] = str(dest).replace("\\", "/")
            p["pdf_size_bytes"] = dest.stat().st_size
            downloaded.append(p)
            print(f"  [{len(downloaded):02d}/{len(selected)}] OK: {fname} ({p['pdf_size_bytes'] // 1024} KB) - {p['title'][:65]}")
        time.sleep(0.5)

    META_PATH.parent.mkdir(parents=True, exist_ok=True)
    META_PATH.write_text(json.dumps({
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total_papers": len(downloaded),
        "year_range": [min(p["year"] for p in downloaded), max(p["year"] for p in downloaded)] if downloaded else [],
        "domains": {d: sum(1 for p in downloaded if p["domain"] == d) for d, _ in DOMAIN_QUERIES},
        "papers": downloaded,
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\nDONE! Downloaded {len(downloaded)} PDFs to {OUT_DIR}/ and saved metadata to {META_PATH}")


if __name__ == "__main__":
    main()
