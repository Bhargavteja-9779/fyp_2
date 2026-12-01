#!/usr/bin/env python3
"""Download WHO GHO OData indicators (AMR-related) to CSV. Usage: fetch_who_gho.py OUTDIR"""
import sys, csv, json, requests
out = sys.argv[1]
codes = ["AMR_INFECT_MRSA","AMR_INFECT_ECOLI","GLASSAMC_TC","GLASSAMC_AWARE","GLASSAMC_GPW13_T4B","AMR_GI_001","AMR_GI_002","AMR_GI_003",
         "GASP_ISOLATESDSR_PROPORTION","GASP_ISOLATESTESTED_NUMBER","GASPRSCRO","GASPRSCIP","GASPRSAZM","GASPRSCFM","GASPRSESC",
         "GASPTICIP","GASPTICFM","GASPTIESC","GASPTIAZM","GASPTICRO","TB_drs_rr_prct"]
cols = ["Id","IndicatorCode","SpatialDimType","SpatialDim","TimeDimType","TimeDim","Dim1Type","Dim1","Dim2Type","Dim2","Dim3Type","Dim3","DataSourceDimType","DataSourceDim","Value","NumericValue","Low","High","Comments","Date"]
for c in codes:
    url = f"https://ghoapi.azureedge.net/api/{c}"; rows = []
    while url:
        r = requests.get(url, timeout=120); r.raise_for_status(); j = r.json()
        rows += j["value"]; url = j.get("@odata.nextLink")
    with open(f"{out}/{c}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(c, len(rows), flush=True)
