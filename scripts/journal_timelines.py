#!/usr/bin/env python3
"""D.3: measure submission->acceptance timelines from PubMed history dates.

For each candidate journal, sample recent research articles (PubMed, last ~12 months,
excluding reviews/editorials/letters/comments), read publisher-deposited history dates
(received, revised, accepted, epublish) and save one CSV per journal plus a summary.

Two samples per journal: all research articles, and an AMR-topic subset.
Restricted to items with an abstract to exclude commentaries.
Limitation: published papers only (rejected manuscripts invisible), so this
underestimates the real author experience.
"""
import csv
import datetime as dt
import os
import sys
import time
import xml.etree.ElementTree as ET

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "journal_selection", "timeline_samples")
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
DATE_RANGE = "2025/12/01:2026/11/30[dp]"
EXCL = "AND hasabstract NOT (review[pt] OR editorial[pt] OR letter[pt] OR comment[pt] OR news[pt] OR published erratum[pt] OR case reports[pt])"
AMR = ('(antimicrobial resistance[tiab] OR antibiotic resistance[tiab] OR antimicrobial[tiab] '
       'OR antibiotic*[tiab] OR resistant[tiab] OR stewardship[tiab] OR carbapenem*[tiab])')
N_SAMPLE = 120

JOURNALS = [
    ("J Antimicrob Chemother", "JAC"), ("JAC Antimicrob Resist", "JAC-AMR"),
    ("Antimicrob Resist Infect Control", "ARIC"), ("Clin Microbiol Infect", "CMI"),
    ("Int J Antimicrob Agents", "IJAA"), ("J Glob Antimicrob Resist", "JGAR"),
    ("Antimicrob Agents Chemother", "AAC"), ("J Infect", "JInfect"),
    ("Lancet Microbe", "LancetMicrobe"), ("Lancet Infect Dis", "LancetID"),
    ("EClinicalMedicine", "eClinMed"), ("Clin Infect Dis", "CID"),
    ("Open Forum Infect Dis", "OFID"), ("PLoS Med", "PLoSMed"), ("BMC Med", "BMCMed"),
    ("BMC Infect Dis", "BMCID"), ("Front Microbiol", "FrontMicrobiol"),
    ("Front Public Health", "FrontPH"), ("Euro Surveill", "EuroSurveill"),
    ("One Health", "OneHealth"), ("J Hosp Infect", "JHI"),
    ("Infect Control Hosp Epidemiol", "ICHE"), ("NPJ Antimicrob Resist", "npjAMR"),
    ("Sci Rep", "SciRep"), ("Int J Med Inform", "IJMI"), ("Int J Infect Dis", "IJID"),
    ("Lancet Reg Health Eur", "LancetRHEurope"), ("J Infect Public Health", "JIPH"),
    ("Antimicrob Steward Healthc Epidemiol", "ASHE"),
]


def get(url, params, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, params=params, timeout=60)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    raise RuntimeError(f"failed {url} {params}")


def esearch(term, n):
    r = get(EU + "esearch.fcgi", {"db": "pubmed", "term": term, "retmax": n,
                                   "sort": "pub_date", "retmode": "json"})
    js = r.json()["esearchresult"]
    return js.get("idlist", []), int(js.get("count", 0))


def pdate(el):
    try:
        y = int(el.findtext("Year")); m = int(el.findtext("Month") or 1); d = int(el.findtext("Day") or 1)
        return dt.date(y, m, d)
    except (TypeError, ValueError):
        return None


def efetch(ids):
    rows = []
    for i in range(0, len(ids), 100):
        r = get(EU + "efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i + 100]), "retmode": "xml"})
        root = ET.fromstring(r.content)
        for art in root.findall("PubmedArticle"):
            pmid = art.findtext(".//PMID")
            doi = ""
            for aid in art.findall(".//ArticleIdList/ArticleId"):
                if aid.get("IdType") == "doi":
                    doi = aid.text or ""
            types = ";".join(t.text or "" for t in art.findall(".//PublicationTypeList/PublicationType"))
            hist = {}
            for h in art.findall(".//PubmedData/History/PubMedPubDate"):
                st = h.get("PubStatus")
                d = pdate(h)
                if d and st in ("received", "revised", "accepted", "aheadofprint", "epublish"):
                    hist.setdefault(st, d)
            title = (art.findtext(".//ArticleTitle") or "")[:200]
            rows.append({"pmid": pmid, "doi": doi, "article_type": types, "title": title,
                         "received": hist.get("received", ""), "revised": hist.get("revised", ""),
                         "accepted": hist.get("accepted", ""),
                         "published_online": hist.get("epublish", hist.get("aheadofprint", ""))})
        time.sleep(0.4)
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[1:])
    for ta, key in JOURNALS:
        if only and key not in only:
            continue
        path = os.path.join(OUT, f"{key}.csv")
        if os.path.exists(path):
            continue
        base = f'"{ta}"[ta] AND {DATE_RANGE} {EXCL}'
        ids_all, n_all = esearch(base, N_SAMPLE)
        ids_amr, n_amr = esearch(f"{base} AND {AMR}", N_SAMPLE)
        ids = list(dict.fromkeys(ids_all + ids_amr))
        rows = efetch(ids) if ids else []
        amr_set = set(ids_amr)
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["journal", "pmid", "doi", "article_type", "amr_topic",
                                              "received", "revised", "accepted", "published_online", "title"])
            w.writeheader()
            for r in rows:
                w.writerow({"journal": key, "amr_topic": int(r["pmid"] in amr_set), **r})
        print(f"{key}: pubmed_count_all={n_all} amr={n_amr} fetched={len(rows)}", flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
