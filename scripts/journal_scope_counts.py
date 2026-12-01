#!/usr/bin/env python3
"""D.4 scope fit: count recent (2025-12..2026-11) PubMed articles per journal that are
population-level/computational AMR studies (surveillance, consumption, stewardship,
time series, prediction models). Writes journal_selection/scope_counts.csv."""
import csv
import os
import time

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = ('(antimicrobial resistance[tiab] OR antibiotic resistance[tiab] OR antimicrobial consumption[tiab] OR antibiotic use[tiab] OR stewardship[tiab]) '
     'AND (surveillance[tiab] OR time series[tiab] OR forecast*[tiab] OR machine learning[tiab] OR prediction model*[tiab] OR ecological[tiab] OR consumption[tiab] OR interrupted[tiab] OR trend*[tiab])')
J = {"FrontMicrobiol": "Front Microbiol", "FrontPH": "Front Public Health", "ASHE": "Antimicrob Steward Healthc Epidemiol",
     "IJID": "Int J Infect Dis", "IJMI": "Int J Med Inform", "LancetID": "Lancet Infect Dis"}
rows = []
for k, ta in J.items():
    for label, rng in (("12m", "2025/12/01:2026/11/30[dp]"), ("24m", "2024/12/01:2026/11/30[dp]")):
        r = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                         params={"db": "pubmed", "term": f'"{ta}"[ta] AND {rng} AND hasabstract AND {Q}', "retmode": "json", "retmax": 0}, timeout=60)
        rows.append({"journal": k, "window": label, "n_pop_amr": int(r.json()["esearchresult"]["count"])}); time.sleep(0.4)
with open(os.path.join(ROOT, "journal_selection/scope_counts.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
