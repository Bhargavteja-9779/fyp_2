"""WHO GLASS (GHO) non-EU external validation panel (PREREGISTRATION Analysis D)."""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

from .load import ROOT

# EU/EEA + UK ISO3 codes: excluded so the external set is independent of EARS-Net/ESAC-Net
EU_EEA_UK = {"AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA",
             "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "ISL", "LIE", "NOR",
             "GBR"}
GHO = {"MRSA": "AMR_INFECT_MRSA", "3GCREC": "AMR_INFECT_ECOLI"}


ARCHIVE = os.path.join(ROOT, "data", "derived", "glass_panel_used.csv")


def load_glass(pair: str, min_years: int = 4) -> pd.DataFrame:
    """Non-EU GLASS panel. If the raw GHO files are absent, the archived panel actually used in the release run
    (data/derived/glass_panel_used.csv; WHO GHO data, attribution WHO) is returned, because WHO revises GHO data."""
    d = os.path.join(ROOT, "data", "raw", "who_gho")
    if not os.path.exists(os.path.join(d, f"{GHO[pair]}.csv")) and os.path.exists(ARCHIVE):
        a = pd.read_csv(ARCHIVE)
        return a[a["pair"] == pair].drop(columns="pair").reset_index(drop=True)
    r = pd.read_csv(os.path.join(d, f"{GHO[pair]}.csv"))[["SpatialDim", "TimeDim", "NumericValue"]]
    c = pd.read_csv(os.path.join(d, "GLASSAMC_TC.csv"))[["SpatialDim", "TimeDim", "NumericValue"]]
    r = r.rename(columns={"SpatialDim": "country", "TimeDim": "year", "NumericValue": "pct"})
    c = c.rename(columns={"SpatialDim": "country", "TimeDim": "year", "NumericValue": "ddd"})
    r = r[~r["country"].isin(EU_EEA_UK)].dropna()
    c = c[~c["country"].isin(EU_EEA_UK) & (c["ddd"] > 0)].dropna()
    c = c.sort_values(["country", "year"])
    c["x"] = np.log(c["ddd"])
    prev = c.assign(year=c["year"] + 1)[["country", "year", "x"]].rename(columns={"x": "x_l1"})
    c = c.merge(prev, on=["country", "year"], how="left")
    m = r.merge(c, on=["country", "year"], how="inner").dropna(subset=["x", "x_l1"])
    m = m[(m["pct"] > 0) & (m["pct"] < 100)]
    n = m.groupby("country")["year"].nunique()
    m = m[m["country"].isin(n[n >= min_years].index)].copy()
    # fractional outcome expressed as pseudo-counts with N = 100 so the binomial GLM code can be reused
    m["N"] = 100.0
    m["R"] = m["pct"]
    m["p"] = m["pct"] / 100
    return m.sort_values(["country", "year"]).reset_index(drop=True)
