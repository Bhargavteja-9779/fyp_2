"""Analyses A (association), B (asymmetry), E (target scenarios) and F (sensitivity helpers).

All estimates are within-country (country fixed effects) and net of common year shocks (year fixed
effects). They are ecological conditional associations, not causal effects.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from ..models.models import ASYM_TERMS, DL_TERMS, expit, fe_fit

TARGETS = {"MRSA": -0.15, "3GCREC": -0.10, "CRKP": -0.05}  # EU 2030 vs 2019 (Council Recommendation 2023)
CONS_TARGET = -0.20


def lincomb(res, names):
    """Sum of coefficients with cluster-robust SE; returns est, se, z-based p and 95% CI."""
    w = np.array([1.0 if n in names else 0.0 for n in res.params.index])
    est = float(w @ res.params.to_numpy())
    se = float(np.sqrt(w @ res.cov_params().to_numpy() @ w))
    z = est / se if se > 0 else np.nan
    p = float(2 * stats.norm.sf(abs(z))) if se > 0 else np.nan
    return {"est": est, "se": se, "p": p, "lo": est - 1.96 * se, "hi": est + 1.96 * se}


def fit_assoc(df: pd.DataFrame, terms=DL_TERMS) -> dict:
    st = fe_fit(df, {}, terms)
    res = st["res"]
    out = {"n_rows": len(df), "n_countries": int(df["country"].nunique()),
           "n_years": int(df["year"].nunique()), "n_isolates": float(df["N"].sum()),
           "scale": float(res.scale), "coef": {t: float(res.params[t]) for t in terms}}
    if terms == ASYM_TERMS:
        pos = [t for t in terms if t.startswith("xpos")]
        neg = [t for t in terms if t.startswith("xneg")]
        out["beta_pos"] = lincomb(res, pos)
        out["beta_neg"] = lincomb(res, neg)
        w = np.array([(1.0 if n in pos else -1.0 if n in neg else 0.0) for n in res.params.index])
        diff = float(w @ res.params.to_numpy())
        se = float(np.sqrt(w @ res.cov_params().to_numpy() @ w))
        out["pos_minus_neg"] = {"est": diff, "se": se, "lo": diff - 1.96 * se, "hi": diff + 1.96 * se,
                                "p": float(2 * stats.norm.sf(abs(diff / se))) if se > 0 else np.nan}
    else:
        out["beta_cum"] = lincomb(res, [t for t in terms if t.startswith("x")])
    out["_state"] = st
    return out


def cluster_bootstrap(df, terms, n_boot, seed, stat_fn):
    """Resample countries with replacement (relabelled to keep duplicates distinct), refit, apply stat_fn."""
    rng = np.random.default_rng(seed)
    countries = df["country"].unique()
    groups = {c: g for c, g in df.groupby("country")}
    vals = []
    for b in range(n_boot):
        pick = rng.choice(countries, len(countries), replace=True)
        bd = pd.concat([groups[c].assign(country=f"{c}#{i}") for i, c in enumerate(pick)], ignore_index=True)
        try:
            st = fe_fit(bd, {}, terms, cov="none")
            vals.append(stat_fn(st, bd))
        except Exception:
            vals.append(np.nan)
    try:
        return np.array(vals, dtype=float)
    except (TypeError, ValueError):
        return vals


def beta_cum_from_state(st, _df):
    return float(sum(st["res"].params[t] for t in st["terms"]))


# ---------------------------------------------------------------- Analysis E: target scenarios
def scenario_change(st, df, cons_change=CONS_TARGET, base_year=2019, end_year=2030, weights="isolates",
                    terms=DL_TERMS):
    """EU-level consumption-attributable relative change in resistant-BSI incidence by end_year.

    For each country with a base_year row: eta_S0 uses log consumption fixed at the base level;
    eta_S1 uses a linear path to (1 + cons_change) x base by end_year, so all lag terms equal the
    end-year path values for lags within the horizon. Country and year effects cancel in the ratio
    except through the nonlinearity of expit, so the base-year linear predictor is used for both.
    Assumes total BSI incidence is unaffected by consumption (PREREGISTRATION Analysis E).
    """
    p = st["res"].params
    base = df[df["year"] == base_year]
    if len(base) == 0:
        return np.nan, pd.DataFrame()
    rows = []
    for _, r in base.iterrows():
        c = r["country"]
        x0 = r["x"]
        path = {y: x0 + np.log(1 + cons_change * (y - base_year) / (end_year - base_year))
                for y in range(base_year, end_year + 1)}
        cfe = p.get(f"c_{c}", 0.0)
        yfe = st["yeff"].get(base_year, 0.0)
        eta_base = p["const"] + cfe + yfe
        if terms == DL_TERMS:
            lin0 = sum(p[t] * x0 for t in terms)
            lin1 = p["x"] * path[end_year] + p["x_l1"] * path[end_year - 1] + p["x_l2"] * path[end_year - 2]
        else:  # asymmetric: decreases enter xneg (cumulative), xpos unchanged
            dneg = {y: path[y] - x0 for y in path}
            lin0 = 0.0
            lin1 = (p["xneg"] * dneg[end_year] + p["xneg_l1"] * dneg[end_year - 1] + p["xneg_l2"] * dneg[end_year - 2])
            eta_base = eta_base + sum(p[t] * r[t] for t in terms)
        p0 = float(expit(eta_base + lin0))
        p1 = float(expit(eta_base + lin1))
        w = r["R"] if weights == "isolates" else 1.0
        rows.append({"country": c, "p_S0": p0, "p_S1": p1, "rel_change": p1 / p0 - 1, "w": w})
    t = pd.DataFrame(rows)
    eu = float(np.sum(t["w"] * t["p_S1"] / t["p_S0"]) / np.sum(t["w"]) - 1)
    return eu, t


def required_reduction(st, df, target, terms=DL_TERMS, grid=np.linspace(0, -0.95, 191)):
    """Smallest consumption reduction r (as negative fraction) with EU change <= target; nan if none."""
    for r in grid:
        eu, _ = scenario_change(st, df, cons_change=r, terms=terms)
        if eu <= target:
            return float(r)
    return np.nan
