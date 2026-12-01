#!/usr/bin/env python3
"""Download OWID grapher CSVs (AMR / antibiotic use). Usage: fetch_owid.py OUTDIR"""
import sys, requests
out = sys.argv[1]
slugs = ["antibiotic-consumption-rate","antibiotic-usage-by-surveillance-category-stacked","antibiotic-usage-in-livestock","antibiotic-use-in-livestock-in-europe",
 "antibiotic-use-livestock-per-kg","sales-antibiotics-livestock-europe","share-of-e-coli-bloodstream-infections-due-to-antimicrobial-resistant-bacteria",
 "share-of-s-aureus-bloodstream-infections-that-are-resistant-to-antibiotics","global-antimicrobial-resistance-and-use-surveillance-system-glass-by-pathogen",
 "number-of-infections-tested-for-antibiotic-susceptibility","global-deaths-from-infections-attributable-to-antimicrobial-resistance","antibiotic-usage-in-children"]
for s in slugs:
    r = requests.get(f"https://ourworldindata.org/grapher/{s}.csv", params={"v":"1","csvType":"full","useColumnShortNames":"false"}, timeout=90)
    print(s, r.status_code, len(r.content))
    if r.ok: open(f"{out}/{s}.csv","wb").write(r.content)
