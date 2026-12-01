#!/usr/bin/env python3
"""E.6.1: candidate reference set = Front Public Health research articles (Dec 2024-Nov 2026)
on population-level AMR / antibiotic consumption, ranked by OpenAlex citations. Writes benchmark/reference_candidates.csv."""
import csv
import os
import time
import xml.etree.ElementTree as ET

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
Q = ('"Front Public Health"[ta] AND 2024/12/01:2026/11/30[dp] AND hasabstract NOT (review[pt] OR systematic review[pt] OR meta-analysis[pt]) '
     'AND (antimicrobial resistance[tiab] OR antibiotic resistance[tiab] OR antimicrobial consumption[tiab] OR antibiotic consumption[tiab] OR antibiotic use[tiab] OR antimicrobial use[tiab] OR carbapenem-resistant[tiab] OR methicillin-resistant[tiab]) '
     'AND (surveillance[tiab] OR trend*[tiab] OR time series[tiab] OR ecological[tiab] OR panel[tiab] OR national[tiab] OR countries[tiab] OR forecast*[tiab] OR model*[tiab] OR burden[tiab])')
def get(u, p):
    for k in range(6):
        r = requests.get(u, params=p, timeout=60)
        if r.status_code == 200 and not r.text.lstrip().startswith("<!DOCTYPE"):
            return r
        time.sleep(3 * (k + 1))
    raise RuntimeError(u)
ids = get(EU + "esearch.fcgi", {"db": "pubmed", "term": Q, "retmax": 300, "retmode": "json"}).json()["esearchresult"]["idlist"]
rows = []
for i in range(0, len(ids), 100):
    root = ET.fromstring(get(EU + "efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i+100]), "retmode": "xml"}).content)
    for a in root.findall("PubmedArticle"):
        doi = next((x.text for x in a.findall(".//ArticleIdList/ArticleId") if x.get("IdType") == "doi"), "")
        rows.append({"pmid": a.findtext(".//PMID"), "doi": doi, "year": a.findtext(".//PubDate/Year"), "title": a.findtext(".//ArticleTitle")})
    time.sleep(0.5)
for r in rows:
    if r["doi"]:
        try:
            w = get("https://api.openalex.org/works/doi:" + r["doi"], {}).json()
            r["cited_by"] = w.get("cited_by_count", 0)
        except Exception:
            r["cited_by"] = ""
        time.sleep(0.15)
rows.sort(key=lambda r: -(r.get("cited_by") or 0))
with open(os.path.join(ROOT, "benchmark/reference_candidates.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["pmid", "doi", "year", "cited_by", "title"]); w.writeheader(); w.writerows(rows)
print(len(rows))
