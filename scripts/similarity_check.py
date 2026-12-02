#!/usr/bin/env python3
"""I.2c: n-gram overlap between the manuscript and abstracts of cited papers (PubMed via DOI).
Writes REVIEW/similarity_report.md. Flags any shared word 8-gram; exit 1 if any 12-gram is shared."""
import json
import os
import re
import time
import xml.etree.ElementTree as ET

import requests
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CACHE = os.path.join(ROOT, "manuscript", "references", "abstract_cache.json")


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def grams(w, n):
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def abstract(doi, cache):
    if doi in cache:
        return cache[doi]
    txt = ""
    for k in range(4):
        try:
            ids = requests.get(EU + "esearch.fcgi", params={"db": "pubmed", "term": f"{doi}[doi]", "retmode": "json"},
                               timeout=60).json()["esearchresult"]["idlist"]
            if ids:
                x = ET.fromstring(requests.get(EU + "efetch.fcgi", params={"db": "pubmed", "id": ids[0], "retmode": "xml"},
                                               timeout=60).content)
                txt = " ".join("".join(a.itertext()) for a in x.findall(".//Abstract/AbstractText"))
            break
        except Exception:
            time.sleep(3 * (k + 1))
    cache[doi] = txt
    time.sleep(0.4)
    return txt


def main():
    ms = open(os.path.join(ROOT, "manuscript", "manuscript_rendered.md"), encoding="utf-8").read()
    ms = ms.split("## References")[0]
    mw = words(ms)
    m8, m12 = grams(mw, 8), grams(mw, 12)
    refs = yaml.safe_load(open(os.path.join(ROOT, "manuscript", "references", "refs.yaml")))
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    rows, worst = [], 0
    for k, r in sorted(refs.items()):
        if not isinstance(r, dict) or not r.get("doi"):
            continue
        a = abstract(r["doi"], cache)
        if not a:
            rows.append((k, r["doi"], "no abstract", 0, 0, ""))
            continue
        aw = words(a)
        s8 = m8 & grams(aw, 8)
        s12 = m12 & grams(aw, 12)
        worst = max(worst, len(s12))
        rows.append((k, r["doi"], "ok", len(s8), len(s12), "; ".join(sorted(s8))[:300]))
    json.dump(cache, open(CACHE, "w"))
    lines = ["# Similarity report (scripts/similarity_check.py)", "",
             "Shared word n-grams between manuscript text (before References) and PubMed abstracts of cited works.",
             "Threshold: any shared 12-gram is a failure; shared 8-grams are listed for review.", "",
             "| ref | doi | status | shared 8-grams | shared 12-grams | examples |", "|---|---|---|---|---|---|"]
    lines += [f"| {k} | {d} | {s} | {a} | {b} | {e} |" for k, d, s, a, b, e in rows]
    n8 = sum(r[3] for r in rows)
    lines += ["", f"Total shared 8-grams: {n8}; references with any 12-gram overlap: {sum(1 for r in rows if r[4])}."]
    open(os.path.join(ROOT, "REVIEW", "similarity_report.md"), "w").write("\n".join(lines) + "\n")
    print(f"similarity: {len(rows)} refs checked, shared 8-grams {n8}, max shared 12-grams {worst}")
    return 1 if worst else 0


if __name__ == "__main__":
    raise SystemExit(main())
