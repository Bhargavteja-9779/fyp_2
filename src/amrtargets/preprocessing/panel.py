"""Build the analysis panel: merge resistance counts with lagged consumption, apply
pre-registered inclusion rules (PREREGISTRATION.md sections 4 and 6), and construct the
partial-sum (asymmetric) exposure terms.

Leakage rule: every exposure term at year t uses consumption from years <= t only.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

MIN_ISOLATES = 30
MIN_DEV_YEARS = 8
YEAR_MIN, YEAR_MAX = 2005, 2024
DEV_END = 2019  # development period 2005-2019; locked test 2020-2024
EXCLUDED_COUNTRIES = {"LI"}


def add_exposure_terms(cons: pd.DataFrame, max_lag: int = 2, dev_only_contiguity: bool = False) -> pd.DataFrame:
    """Per country: x = ln(ddd), lags x_l1..x_lL, partial sums xpos/xneg and their lags.

    Lags require consecutive years; a gap makes the lag missing (no carrying across gaps).
    """
    out = []
    for c, g in cons.sort_values(["country", "year"]).groupby("country"):
        # keep the latest contiguous run of years only (partial sums need one anchor per country)
        yrs = g["year"].to_numpy()
        if dev_only_contiguity:  # A2.7: anchor on the latest unbroken run within development years, extend forward
            dv = yrs[yrs <= DEV_END]
            if len(dv):
                br = np.where(np.diff(dv) != 1)[0]
                start = dv[br[-1] + 1] if len(br) else dv[0]
                run = [y for y in yrs if y >= start]
                keep = [run[0]]
                for y in run[1:]:
                    if y == keep[-1] + 1:
                        keep.append(y)
                    else:
                        break
                g = g[g["year"].isin(keep)]
        else:
            breaks = np.where(np.diff(yrs) != 1)[0]
            if len(breaks):
                g = g[g["year"] >= yrs[breaks[-1] + 1]]
        g = g.set_index("year").reindex(range(g["year"].min(), g["year"].max() + 1))
        g["country"] = c
        g["x"] = np.log(g["ddd"])
        dx = g["x"].diff()
        pos = dx.clip(lower=0).fillna(0.0)
        neg = dx.clip(upper=0).fillna(0.0)
        # partial sums anchored at the first observed year; NaN once a gap appears in x
        valid = g["x"].notna().cumprod().astype(bool)
        g["xpos"] = pos.cumsum().where(valid)
        g["xneg"] = neg.cumsum().where(valid)
        g["x0"] = g["x"].iloc[0]
        for lag in range(1, max_lag + 1):
            for v in ("x", "xpos", "xneg"):
                g[f"{v}_l{lag}"] = g[v].shift(lag)
        for lead in (1, 2):
            g[f"x_f{lead}"] = g["x"].shift(-lead)
        out.append(g.reset_index().rename(columns={"index": "year"}))
    return pd.concat(out, ignore_index=True)


def build_panel(ears: pd.DataFrame, cons: pd.DataFrame, max_lag: int = 2, min_isolates: int = MIN_ISOLATES,
                year_min: int = YEAR_MIN, year_max: int = YEAR_MAX, dev_only_contiguity: bool = False) -> tuple[pd.DataFrame, dict]:
    """Return (panel, flow) where flow counts rows dropped at each pre-registered step."""
    flow = {}
    e = ears[~ears["country"].isin(EXCLUDED_COUNTRIES)].copy()
    flow["ears_rows_all"] = len(e)
    e = e[(e["year"] >= year_min) & (e["year"] <= year_max)]
    flow["after_year_window"] = len(e)
    e = e[e["N"] >= min_isolates]
    flow["after_min_isolates"] = len(e)
    x = add_exposure_terms(cons, max_lag=max_lag, dev_only_contiguity=dev_only_contiguity)
    m = e.merge(x, on=["country", "year"], how="inner")
    flow["after_merge_consumption"] = len(m)
    need = ["x"] + [f"x_l{lag}" for lag in range(1, max_lag + 1)]
    m = m.dropna(subset=need)
    flow["after_complete_lags"] = len(m)
    dev_years = m[m["year"] <= DEV_END].groupby(["pair", "country"])["year"].nunique()
    ok = dev_years[dev_years >= MIN_DEV_YEARS].index
    m = m.set_index(["pair", "country"]).loc[lambda d: d.index.isin(ok)].reset_index()
    flow["after_min_dev_years"] = len(m)
    m["period"] = np.where(m["year"] <= DEV_END, "dev", "test")
    return m.sort_values(["pair", "country", "year"]).reset_index(drop=True), flow
