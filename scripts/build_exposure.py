#!/usr/bin/env python3
"""Build the analysis exposure table from MACHINE-READABLE ESAC-Net sources only.

Priority per country-year (newest machine-readable vintage first):
  J01_total:      AER 2025 PDF text -> AER 2021 PDF text -> AER 2019 xlsx (community D18 + hospital D19,
                  or cells already marked total care in that annex)
  J01_community / J01_hospital: AER 2025 PDF text -> AER 2021 PDF text -> AER 2019 xlsx
Values transcribed from image-only tables are NOT used; they serve as an independent cross-check
(agreement written to data/derived/exposure_crosscheck.csv). Decided before any outcome analysis
(PREREGISTRATION Deviations, 2026-12-01).
Output: data/derived/esac_exposure_machine.csv (same columns as esac_consumption_panel.csv).
"""
import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "derived")
L = pd.read_csv(os.path.join(D, "esac_consumption_long.csv"))
L["img"] = L["flag"].fillna("").str.contains("image")
mach = L[~L["img"]].copy()

CHAIN = [(2025, "ESAC-Net-AER-2025.pdf"), (2021, "ESAC-Net_AER_2021_final-rev.pdf"),
         (2019, "2020-11-14-ESAC-Net_report_2019_downloadable_tables.xlsx")]


def chain(indicator):
    rows = {}
    for vint, f in CHAIN:
        s = mach[(mach["indicator"] == indicator) & (mach["source_report_year"] == vint) & (mach["source_file"] == f)]
        for _, r in s.iterrows():
            rows.setdefault((r["country_code"], int(r["year"])), r)
    return rows


out = []
for ind in ("J01_community", "J01_hospital", "J01_total"):
    rows = chain(ind)
    if ind == "J01_total":
        # fill from 2019 xlsx community + hospital where both exist and total missing
        x = mach[(mach["source_file"] == CHAIN[2][1])]
        com = x[x["indicator"] == "J01_community"].set_index(["country_code", "year"])
        hos = x[x["indicator"] == "J01_hospital"].set_index(["country_code", "year"])
        for k in com.index.intersection(hos.index):
            key = (k[0], int(k[1]))
            if key not in rows:
                r = com.loc[k].copy()
                r["indicator"] = "J01_total"
                r["value"] = float(com.loc[k, "value"]) + float(hos.loc[k, "value"])
                r["flag"] = "sum of community and hospital (AER 2019 xlsx D18+D19)"
                r["country_code"], r["year"] = key
                rows[key] = r
    for r in rows.values():
        out.append(r)
ex = pd.DataFrame(out)[["country_code", "country_name", "year", "indicator", "value", "unit", "flag",
                        "source_report_year", "source_file", "source_table", "source_page"]]
ex = ex.sort_values(["indicator", "country_code", "year"]).reset_index(drop=True)
ex.to_csv(os.path.join(D, "esac_exposure_machine.csv"), index=False)

# cross-check against image transcriptions of the same country-year-indicator (any vintage)
img = L[L["img"] & L["indicator"].isin(["J01_total", "J01_community", "J01_hospital"])]
m = img.merge(ex, on=["country_code", "year", "indicator"], suffixes=("_img", "_mach"))
m["rel_diff"] = m["value_img"] / m["value_mach"] - 1
m[["country_code", "year", "indicator", "source_report_year_img", "value_img", "source_report_year_mach",
   "value_mach", "rel_diff"]].to_csv(os.path.join(D, "exposure_crosscheck.csv"), index=False)
for ind, g in ex.groupby("indicator"):
    gg = g[(g["year"] >= 2010) & (g["year"] <= 2024)]
    print(f"{ind}: {len(gg)} country-years 2010-2024, {gg['country_code'].nunique()} countries")
print(f"cross-check: n={len(m)}, |rel diff|<=1%: {np.mean(m['rel_diff'].abs() <= 0.01):.3f}, "
      f"<=5%: {np.mean(m['rel_diff'].abs() <= 0.05):.3f}, max {m['rel_diff'].abs().max():.3f}")
