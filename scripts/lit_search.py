#!/usr/bin/env python3
"""E.1: run logged literature searches (PubMed E-utilities + OpenAlex) and append to
literature/search_log.csv (date, engine, query, n_hits, top hits). Usage:
    python scripts/lit_search.py "label" "pubmed query" ["openalex search string"]
or with no args runs the built-in landscape query set."""
import csv
import datetime as dt
import json
import os
import sys
import time
import xml.etree.ElementTree as ET

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "literature", "search_log.csv")
HITS = os.path.join(ROOT, "literature", "search_hits.jsonl")
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

LANDSCAPE = [
    ("consumption-resistance ecological Europe", '(antibiotic consumption[tiab] OR antimicrobial consumption[tiab] OR antibiotic use[tiab]) AND resistance[tiab] AND (Europe*[tiab] OR EARS-Net[tiab] OR ESAC-Net[tiab]) AND (ecological[tiab] OR country[tiab] OR countries[tiab])'),
    ("consumption-resistance panel causal", '(antibiotic consumption[tiab] OR antibiotic use[tiab]) AND resistance[tiab] AND (panel[tiab] OR fixed effects[tiab] OR distributed lag[tiab] OR granger[tiab] OR causal[tiab] OR instrumental[tiab])'),
    ("EU 2030 AMR targets", '(Council Recommendation[tiab] OR 2030 target*[tiab] OR EU target*[tiab]) AND (antimicrobial[tiab] OR antibiotic[tiab])'),
    ("AMR forecasting surveillance", '(antimicrobial resistance[tiab] OR antibiotic resistance[tiab]) AND (forecast*[tiab] OR projection*[tiab] OR nowcast*[tiab]) AND (surveillance[tiab] OR country[tiab] OR national[tiab])'),
    ("GLASS EARS-Net trends", '(GLASS[tiab] OR EARS-Net[tiab] OR "Surveillance Atlas"[tiab]) AND (trend*[tiab] OR time series[tiab] OR spatial[tiab])'),
    ("One Health animal-human consumption resistance", '(One Health[tiab] OR food-producing animals[tiab] OR veterinary[tiab] OR livestock[tiab]) AND (antimicrobial consumption[tiab] OR antibiotic use[tiab] OR sales[tiab]) AND resistance[tiab] AND (human*[tiab]) AND (country[tiab] OR countries[tiab] OR ecological[tiab])'),
    ("stewardship interrupted time series", '(antimicrobial stewardship[tiab] OR antibiotic policy[tiab]) AND (interrupted time series[tiab] OR segmented regression[tiab] OR synthetic control[tiab] OR difference-in-differences[tiab])'),
    ("AWaRe Access share outcomes", '(AWaRe[tiab] OR "Access antibiotics"[tiab]) AND (resistance[tiab] OR target*[tiab])'),
    ("empiric therapy resistance prediction ML", '(machine learning[tiab] OR prediction model*[tiab]) AND (antimicrobial resistance[tiab] OR antibiotic resistance[tiab] OR susceptibility[tiab]) AND (empiric*[tiab]) AND (validation[tiab])'),
    ("WISCA weighted incidence syndromic antibiogram", '(weighted-incidence syndromic combination antibiogram[tiab] OR WISCA[tiab] OR syndromic antibiogram[tiab])'),
    ("AMR burden attributable deaths modelling", '(antimicrobial resistance[tiab]) AND (burden[tiab]) AND (attributable[tiab] OR associated deaths[tiab]) AND (model*[tiab])'),
    ("surveillance sampling bias blood culture rate", '(antimicrobial resistance[tiab] OR EARS-Net[tiab]) AND (blood culture rate*[tiab] OR sampling bias[tiab] OR testing bias[tiab] OR representativeness[tiab])'),
    ("AMR prediction models reporting quality meta-research", '(antimicrobial resistance[tiab] OR antibiotic resistance[tiab]) AND (prediction model*[tiab] OR machine learning[tiab]) AND (systematic review[tiab] OR risk of bias[tiab] OR PROBAST[tiab])'),
    ("governance socioeconomic determinants AMR", '(antimicrobial resistance[tiab]) AND (governance[tiab] OR corruption[tiab] OR socioeconomic[tiab] OR GDP[tiab] OR sanitation[tiab]) AND (countries[tiab] OR global[tiab])'),
    ("COVID-19 effect antibiotic consumption resistance Europe", '(COVID-19[tiab]) AND (antibiotic consumption[tiab] OR antimicrobial consumption[tiab]) AND (resistance[tiab]) AND (Europe*[tiab] OR EU[tiab])'),
    ("carbapenem consumption resistance Klebsiella country", '(carbapenem*[tiab]) AND (consumption[tiab] OR use[tiab]) AND (Klebsiella[tiab] OR Acinetobacter[tiab]) AND (countries[tiab] OR ecological[tiab] OR national[tiab])'),
]


def pubmed(q, n=10):
    for k in range(6):
        r = requests.get(EU + "esearch.fcgi", params={"db": "pubmed", "term": q, "retmax": n, "sort": "relevance", "retmode": "json"}, timeout=60)
        try:
            js = r.json()["esearchresult"]
            break
        except (ValueError, KeyError):
            time.sleep(3 * (k + 1))
    else:
        raise RuntimeError("esearch failed")
    ids, count = js.get("idlist", []), int(js.get("count", 0))
    hits = []
    if ids:
        for k in range(5):
            x = requests.get(EU + "efetch.fcgi", params={"db": "pubmed", "id": ",".join(ids), "retmode": "xml"}, timeout=60)
            try:
                root = ET.fromstring(x.content)
                break
            except ET.ParseError:
                time.sleep(3 * (k + 1))
        else:
            raise RuntimeError("efetch failed")
        for a in root.findall("PubmedArticle"):
            doi = next((i.text for i in a.findall(".//ArticleIdList/ArticleId") if i.get("IdType") == "doi"), "")
            hits.append({"pmid": a.findtext(".//PMID"), "doi": doi, "year": a.findtext(".//PubDate/Year") or (a.findtext(".//PubDate/MedlineDate") or "")[:4],
                         "journal": a.findtext(".//Journal/ISOAbbreviation"), "title": a.findtext(".//ArticleTitle"),
                         "abstract": " ".join((t.text or "") for t in a.findall(".//Abstract/AbstractText"))[:3000]})
    return count, hits


def openalex(q, n=10):
    r = requests.get("https://api.openalex.org/works", params={"search": q, "per-page": n, "sort": "relevance_score:desc",
                                                              "filter": "from_publication_date:2015-01-01"}, timeout=60)
    js = r.json()
    hits = [{"doi": (w.get("doi") or "").replace("https://doi.org/", ""), "year": w.get("publication_year"),
             "journal": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
             "title": w.get("title"), "cited_by": w.get("cited_by_count")} for w in js.get("results", [])]
    return js.get("meta", {}).get("count", 0), hits


def run(label, pq, oq=None):
    today = dt.date.today().isoformat()
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f, open(HITS, "a") as h:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "label", "engine", "query", "n_hits", "top_hits"])
        c, hits = pubmed(pq)
        w.writerow([today, label, "pubmed", pq, c, " | ".join(f"{x['year']} {x['journal']}: {x['title']} (doi:{x['doi']})" for x in hits[:5])])
        for x in hits:
            h.write(json.dumps({"label": label, "engine": "pubmed", **x}) + "\n")
        time.sleep(0.4)
        oq = oq or label
        c2, hits2 = openalex(oq)
        w.writerow([today, label, "openalex", oq, c2, " | ".join(f"{x['year']} {x['journal']}: {x['title']} (doi:{x['doi']}, cites {x['cited_by']})" for x in hits2[:5])])
        for x in hits2:
            h.write(json.dumps({"label": label, "engine": "openalex", **x}) + "\n")
    print(f"{label}: pubmed {c}, openalex {c2}")


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        done = set()
        if os.path.exists(LOG):
            done = {r["label"] for r in csv.DictReader(open(LOG))}
        for lab, q in LANDSCAPE:
            if lab not in done:
                run(lab, q)
                time.sleep(1)
