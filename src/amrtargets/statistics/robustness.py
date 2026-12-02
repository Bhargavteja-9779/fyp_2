"""PREREGISTRATION Amendment A1 (post hoc, after review cycle 1): required coefficient, specification multiverse,
reconciliation with Toprak Tuncer 2026, and inference helpers with a t(G-1) reference distribution."""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from ..models.models import elogit, expit
from .association import scenario_change


def t_inference(est, se, G):
    """Two-sided p-value and 95% CI with a t(G-1) reference."""
    df = max(G - 1, 1)
    t = est / se if se > 0 else np.nan
    q = stats.t.ppf(0.975, df)
    return {"est": float(est), "se": float(se), "df": df, "p": float(2 * stats.t.sf(abs(t), df)),
            "lo": float(est - q * se), "hi": float(est + q * se)}


# ------------------------------------------------------------------ A1.1 required coefficient
def eu_change_for_beta(st, df, beta, cons_change=-0.20, weights="isolates", base_year=2019, end_year=2030,
                       path="linear"):
    """EU change implied by a cumulative coefficient `beta` spread equally over the model's lag terms: each country's
    fitted 2019 linear predictor is held fixed and beta x (mean change in log consumption over the lag years) is
    added. path='linear' (pre-registered) or 'immediate' (sustained cut from base_year+1). weights: 'isolates'
    (2019 resistant isolates), 'equal', or a pandas Series of weights indexed by country."""
    p = st["res"].params
    L = len(st["terms"])
    base = df[df["year"] == base_year]

    def frac(y):
        if path == "immediate":
            return np.log(1 + cons_change)
        return np.log(1 + cons_change * (y - base_year) / (end_year - base_year))

    d = float(np.mean([frac(end_year - lag) for lag in range(L)]))
    num = den = 0.0
    for _, r in base.iterrows():
        eta0 = p["const"] + p.get(f"c_{r['country']}", 0.0) + st["yeff"].get(base_year, 0.0) + sum(p[t] * r[t] for t in st["terms"])
        ratio = expit(eta0 + beta * d) / expit(eta0)
        if isinstance(weights, pd.Series):
            w = float(weights.get(r["country"], 0.0))
        else:
            w = r["R"] if weights == "isolates" else 1.0
        num += w * ratio
        den += w
    return float(num / den - 1)


def required_beta(st, df, target, lo=0.0, hi=30.0, tol=1e-4, **kw):
    """Smallest beta >= 0 whose implied EU change equals the target (bisection; change is monotone in beta)."""
    f = lambda b: eu_change_for_beta(st, df, b, **kw) - target  # noqa: E731
    if f(hi) > 0:
        return np.nan
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


# ------------------------------------------------------------------ A1.2 estimators for the multiverse
def _fe_design(df, terms, trends=False):
    X = df[terms].astype(float).copy()
    cs, ys = sorted(df["country"].unique()), sorted(df["year"].unique())
    for c in cs[1:]:
        X[f"c_{c}"] = (df["country"] == c).astype(float)
        if trends:
            X[f"tr_{c}"] = (df["country"] == c) * (df["year"] - 2012.0)
    for y in ys[1:]:
        X[f"y_{y}"] = (df["year"] == y).astype(float)
    return sm.add_constant(X, has_constant="add")


def fit_spec(df, terms, estimator):
    """Return dict(est, se, G, n) for the cumulative coefficient of `terms` under one estimator."""
    df = df.dropna(subset=terms).copy()
    G = df["country"].nunique()
    groups = pd.factorize(df["country"])[0]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if estimator in ("fe_w", "fe_uw", "fe_trend"):
            X = _fe_design(df, terms, trends=(estimator == "fe_trend"))
            y = (df["R"] / df["N"]).to_numpy(float)
            w = df["N"].to_numpy(float) if estimator in ("fe_w", "fe_trend") else None
            res = sm.GLM(y, X, family=sm.families.Binomial(), var_weights=w).fit(
                scale="X2", cov_type="cluster", cov_kwds={"groups": groups})
        elif estimator == "fd":
            d = df.sort_values(["country", "year"]).copy()
            d["y"] = elogit(d["R"], d["N"])
            g = d.groupby("country")
            consecutive = g["year"].diff() == 1
            d["dy"] = g["y"].diff()
            dterms = []
            for t in terms:
                d[f"d_{t}"] = g[t].diff()
                dterms.append(f"d_{t}")
            d = d[consecutive].dropna(subset=["dy"] + dterms)
            X = d[dterms].astype(float).copy()
            for yv in sorted(d["year"].unique())[1:]:
                X[f"y_{yv}"] = (d["year"] == yv).astype(float)
            X = sm.add_constant(X, has_constant="add")
            res = sm.OLS(d["dy"].to_numpy(float), X).fit(cov_type="cluster",
                                                         cov_kwds={"groups": pd.factorize(d["country"])[0]})
            terms = dterms
            df = d
            G = d["country"].nunique()
        else:
            raise ValueError(estimator)
    w = np.array([1.0 if n in terms else 0.0 for n in res.params.index])
    est = float(w @ res.params.to_numpy())
    se = float(np.sqrt(w @ res.cov_params().to_numpy() @ w))
    return {**t_inference(est, se, G), "G": int(G), "n": int(len(df))}


# ------------------------------------------------------------------ A1.3 reconciliation steps (linear OLS variants)
def fit_linear_twfe(df, ycol, xcols, weights=None):
    X = _fe_design(df, xcols)
    res = sm.WLS(df[ycol].to_numpy(float), X, weights=weights if weights is not None else 1.0).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(df["country"])[0]})
    w = np.array([1.0 if n in xcols else 0.0 for n in res.params.index])
    est = float(w @ res.params.to_numpy())
    se = float(np.sqrt(w @ res.cov_params().to_numpy() @ w))
    return {**t_inference(est, se, df["country"].nunique()), "G": int(df["country"].nunique()), "n": int(len(df))}


def pct_change_scenario(st, df, weights_by=None):
    """Helper kept for population weighting: weights_by is a Series indexed by country."""
    eu, tab = scenario_change(st, df, weights="equal")
    if weights_by is None or tab.empty:
        return eu, tab
    w = tab["country"].map(weights_by).fillna(0).to_numpy(float)
    ratio = (tab["p_S1"] / tab["p_S0"]).to_numpy(float)
    return float(np.sum(w * ratio) / np.sum(w) - 1), tab


def implied_ratio(eta0, beta, dlogc):
    return expit(eta0 + beta * dlogc) / expit(eta0)
