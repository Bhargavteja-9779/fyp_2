#!/usr/bin/env python3
"""Minimal ResistanceMap probe: replays the same getData.php calls the public site makes (token is embedded in the page JS).
Limited scope: antibiotic-use map (all antibiotics, DDD) per year + one resistance map sample. Usage: fetch_resistancemap.py OUTDIR"""
import sys, json, time, requests, re
out = sys.argv[1]; U = "https://resistancemap.onehealthtrust.org/getData.php"
page = requests.get("https://resistancemap.onehealthtrust.org/AntibioticUse.php", timeout=60).text
tok_use = re.search(r'accessvariable: "([^"]+)"', page).group(1)
rows = []
for y in range(1995, 2025):
    r = requests.post(U, data={"abxId": -99, "charttype": "map", "page": "use", "defaultValues": "true", "units": "DDD", "year": y, "accessvariable": tok_use}, timeout=60)
    try: j = r.json()
    except Exception: print(y, "non-json", r.status_code); continue
    d = j[1] if len(j) > 1 and isinstance(j[1], list) else []
    print(y, len(d), flush=True)
    for x in d: x["requested_year"] = y; rows.append(x)
    time.sleep(1.5)
json.dump(rows, open(f"{out}/use_all_antibiotics_map_by_year.json", "w"))
import csv
with open(f"{out}/use_all_antibiotics_map_by_year.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["requested_year","Year","ISO3","code","CountryName","Sector","value"], extrasaction="ignore"); w.writeheader(); w.writerows(rows)
