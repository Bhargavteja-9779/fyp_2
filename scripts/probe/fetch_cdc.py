#!/usr/bin/env python3
"""Download CDC Socrata AMR datasets. Usage: fetch_cdc.py OUTDIR"""
import sys, requests
out = sys.argv[1]; B = "https://data.cdc.gov/resource"
jobs = {"nhsn_amr_national_all_event_types.csv": ("7wz3-n6um", {"$where": "source='national' AND event_type='All Infectious Event Type Data'", "$limit": 200000, "$order": ":id"}),
        "arpsp_iqvia_antibiotic_use.csv": ("533q-q3rp", {"$limit": 50000, "$order": ":id"})}
for fn, (rid, p) in jobs.items():
    r = requests.get(f"{B}/{rid}.csv", params=p, timeout=300); r.raise_for_status()
    open(f"{out}/{fn}", "wb").write(r.content); print(fn, len(r.content))
