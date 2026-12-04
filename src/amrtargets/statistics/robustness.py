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
                       path="linear", lag_shares=None):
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

    if lag_shares is None:  # equal spreading over lags (primary)
        d = float(np.mean([frac(end_year - lag) for lag in range(L)]))
    else:  # A8.4(ii): estimated lag profile, shares sum to one
        d = float(sum(s * frac(end_year - lag) for lag, s in enumerate(lag_shares)))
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
        if estimator in ("fe_w", "fe_uw", "fe_trend", "fe_sqrtw", "fe_capw", "fe_tw"):
            X = _fe_design(df, terms, trends=(estimator == "fe_trend"))
            y = (df["R"] / df["N"]).to_numpy(float)
            w = _weights(df, estimator)
            res = sm.GLM(y, X, family=sm.families.Binomial(), var_weights=w).fit(
                scale="X2", cov_type="cluster", cov_kwds={"groups": groups})
        elif estimator in ("fd_w", "ld3", "ld3_w", "ld5", "ld5_w"):
            k = 1 if estimator == "fd_w" else int(estimator[2])
            res, terms, df, G = _diff_fit(df, terms, k, weighted=estimator.endswith("_w"))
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


def _weights(df, estimator):
    """A7.3/A7.6 weight schemes for the levels model (None = unweighted)."""
    N = df["N"].to_numpy(float)
    if estimator in ("fe_w", "fe_trend"):
        return N
    if estimator == "fe_uw":
        return None
    if estimator == "fe_sqrtw":
        return np.sqrt(N)
    if estimator == "fe_capw":
        return np.minimum(N, 1000.0)
    if estimator == "fe_tw":  # each country's total weight proportional to its 2019 resistant isolates
        r19 = df[df["year"] == 2019].set_index("country")["R"]
        tot = df.groupby("country")["N"].transform("sum")
        return (N / tot.to_numpy(float)) * df["country"].map(r19).fillna(0).to_numpy(float) + 1e-9
    raise ValueError(estimator)


def _diff_fit(df, terms, k, weighted):
    """A7.2: k-year differences on non-overlapping windows (k=1: all consecutive years) of the empirical logit,
    year effects, optional inverse-variance weights; cluster-robust by country."""
    d = df.sort_values(["country", "year"]).copy()
    d["y"] = elogit(d["R"], d["N"])
    d["v"] = 1 / (d["R"] + 0.5) + 1 / (d["N"] - d["R"] + 0.5)
    if k > 1:
        first = d.groupby("country")["year"].transform("min")
        d = d[((d["year"] - first) % k) == 0].copy()
    g = d.groupby("country")
    ok = g["year"].diff() == k
    d["dy"] = g["y"].diff()
    d["dv"] = d["v"] + g["v"].shift(1)
    dterms = []
    for t in terms:
        d[f"d_{t}"] = g[t].diff()
        dterms.append(f"d_{t}")
    d = d[ok].dropna(subset=["dy", "dv"] + dterms)
    X = d[dterms].astype(float).copy()
    for yv in sorted(d["year"].unique())[1:]:
        X[f"y_{yv}"] = (d["year"] == yv).astype(float)
    X = sm.add_constant(X, has_constant="add")
    w = (1 / d["dv"]).to_numpy(float) if weighted else np.ones(len(d))
    res = sm.WLS(d["dy"].to_numpy(float), X, weights=w).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d["country"])[0]})
    return res, dterms, d, d["country"].nunique()


def effective_clusters(df, terms):
    """A7.4: G* of Carter, Schnepel and Steigerwald (2017) for the sum of `terms` in the primary weighted binomial
    model, using the IRLS-weighted design: gamma_g = a' (X'WX)^-1 X_g'W_g X_g (X'WX)^-1 a."""
    df = df.dropna(subset=terms).copy()
    X = _fe_design(df, terms)
    y = (df["R"] / df["N"]).to_numpy(float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = sm.GLM(y, X, family=sm.families.Binomial(), var_weights=df["N"].to_numpy(float)).fit()
    mu = res.fittedvalues.to_numpy(float)
    W = df["N"].to_numpy(float) * mu * (1 - mu)
    Xa = X.to_numpy(float)
    A_ = np.linalg.pinv(Xa.T @ (Xa * W[:, None]))
    a = np.array([1.0 if n in terms else 0.0 for n in X.columns])
    v = A_ @ a
    gam = []
    for c in df["country"].unique():
        m = (df["country"] == c).to_numpy()
        Xg = Xa[m]
        gam.append(float(v @ (Xg.T @ (Xg * W[m][:, None])) @ v))
    gam = np.array(gam)
    G = len(gam)
    Gam = float(np.sum((gam - gam.mean()) ** 2) / (G * gam.mean() ** 2))
    return {"G": G, "G_star": float(G / (1 + Gam)), "max_share": float(gam.max() / gam.sum())}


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


def speccurve_permutation(df, nperm, seed, specs=None):
    """A8.6/A10.2: median beta_cum across total-consumption specifications versus permutations in which whole
    consumption series (x, x_l1, x_l2) are reassigned between countries (years aligned; non-overlapping years drop)."""
    specs = specs or [(e, lg) for e in ("fe_w", "fe_uw", "fe_trend", "fd") for lg in (["x", "x_l1"], ["x", "x_l1", "x_l2"])]
    obs = float(np.median([fit_spec(df, lg, e)["est"] for e, lg in specs]))
    rng = np.random.default_rng(seed)
    cs = sorted(df["country"].unique())
    xcols = ["x", "x_l1", "x_l2"]
    xs = {c: df[df["country"] == c].set_index("year")[xcols] for c in cs}
    base = {c: df[df["country"] == c].drop(columns=xcols).set_index("year") for c in cs}
    null = []
    for _ in range(nperm):
        perm = dict(zip(cs, rng.permutation(cs)))
        pdf = pd.concat([base[c].join(xs[perm[c]], how="inner").reset_index() for c in cs], ignore_index=True)
        try:
            null.append(float(np.median([fit_spec(pdf, lg, e)["est"] for e, lg in specs])))
        except Exception:
            pass
    null = np.array(null)
    return {"median_obs": obs, "n_perm": int(len(null)),
            "p_two_sided": float((np.sum(np.abs(null) >= abs(obs)) + 1) / (len(null) + 1))}


def tau2_logit(df, terms):
    """A13: between-country-year variance of the empirical logit beyond binomial variation (method of moments,
    truncated at 0), from the primary weighted binomial fixed-effects model."""
    d = df.dropna(subset=terms)
    X = _fe_design(d, terms)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = sm.GLM((d["R"] / d["N"]).to_numpy(float), X, family=sm.families.Binomial(),
                     var_weights=d["N"].to_numpy(float)).fit()
    mu = np.asarray(res.fittedvalues, float)
    eta = np.log(mu / (1 - mu))
    y = np.asarray(elogit(d["R"], d["N"]), float)
    vb = 1 / (d["N"].to_numpy(float) * mu * (1 - mu))
    return float(max(np.mean((y - eta) ** 2 - vb), 0.0))


def weight_vector(df, scheme, tau2=0.0):
    N = df["N"].to_numpy(float)
    if scheme == "N":
        return N
    if scheme == "sqrtN":
        return np.sqrt(N)
    if scheme == "none":
        return None
    if scheme == "vc":  # inverse of total logit-scale variance, rescaled to binomial var_weights
        p = ((df["R"] + 0.5) / (df["N"] + 1)).to_numpy(float)
        vb = 1 / (N * p * (1 - p))
        return (1 / (vb + tau2)) / (p * (1 - p))
    raise ValueError(scheme)


def fit_weighted(df, terms, weights, trends=False, cluster=True):
    """Binomial FE model (optionally with country trends) with given var_weights; returns est and t(G-1) inference."""
    df = df.dropna(subset=terms)
    X = _fe_design(df, terms, trends=trends)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        kw = {"cov_type": "cluster", "cov_kwds": {"groups": pd.factorize(df["country"])[0]}} if cluster else {}
        res = sm.GLM((df["R"] / df["N"]).to_numpy(float), X, family=sm.families.Binomial(),
                     var_weights=weights).fit(scale="X2", **kw)
    a = np.array([1.0 if n in terms else 0.0 for n in res.params.index])
    est = float(a @ res.params.to_numpy())
    if not cluster:
        return {"est": est}
    se = float(np.sqrt(a @ res.cov_params().to_numpy() @ a))
    return {**t_inference(est, se, df["country"].nunique()), "G": int(df["country"].nunique())}
