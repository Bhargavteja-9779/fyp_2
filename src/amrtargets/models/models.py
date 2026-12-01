"""Forecasting / association models M0-M6 (PREREGISTRATION.md Analysis C).

All models share one interface:
    fit(train: DataFrame, cfg: dict) -> state
    predict(state, frame: DataFrame) -> np.ndarray of predicted logit(p) for rows of `frame`
`train` contains rows with year <= origin; `frame` contains rows to forecast (year > origin) with
observed consumption terms (conditional forecasts). Lagged OUTCOMES are never taken from `frame`.
"""
from __future__ import annotations

import itertools
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.ensemble import HistGradientBoostingRegressor

EPS = 0.5  # continuity correction for empirical logits


def elogit(R, N):
    R, N = np.asarray(R, float), np.asarray(N, float)
    return np.log((R + EPS) / (N - R + EPS))


def expit(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, float)))


# ---------------------------------------------------------------- tuning grids (budget <= 20 each)
GRIDS = {
    "M0": [{}],
    "M1": [{"window": w, "phi": f} for w in (4, 5, 6, 7, 8, 10, 12, 15) for f in (1.0, 0.8)],
    "M2": [{"alpha": a, "beta": b} for a in (0.2, 0.4, 0.6, 0.8, 1.0) for b in (0.0, 0.1, 0.2, 0.3)],
    "M3": [{"k": k, "phi": f} for k in (1, 2, 3, 4, 5) for f in (1.0, 0.5, 0.0)],
    "M4": None,  # filled below (20 random configs from a grid, seed 0)
    "M5": [{"k": k, "phi": f} for k in (1, 2, 3, 4, 5) for f in (1.0, 0.5, 0.0)],
    "M6": [{"k": k, "phi": f} for k in (1, 2, 3, 4, 5) for f in (1.0, 0.5, 0.0)],
}
_full = [dict(zip(("learning_rate", "max_depth", "max_iter", "min_samples_leaf", "l2_regularization"), v))
         for v in itertools.product((0.03, 0.1), (2, 3, None), (100, 300), (10, 20), (0.0, 1.0))]
GRIDS["M4"] = [_full[i] for i in np.random.default_rng(0).choice(len(_full), 20, replace=False)]

DL_TERMS = ["x", "x_l1", "x_l2"]
ASYM_TERMS = ["xpos", "xpos_l1", "xpos_l2", "xneg", "xneg_l1", "xneg_l2"]


# ---------------------------------------------------------------- M0 persistence
def m0_fit(train, cfg):
    last = train.sort_values("year").groupby("country").tail(1)
    return dict(zip(last["country"], elogit(last["R"], last["N"])))


def m0_predict(st, frame):
    return frame["country"].map(st).to_numpy(float)


# ---------------------------------------------------------------- M1 country linear trend (logit)
def m1_fit(train, cfg):
    st = {}
    for c, g in train.groupby("country"):
        g = g.sort_values("year").tail(cfg["window"])
        y = elogit(g["R"], g["N"])
        if len(g) >= 3:
            b, a = np.polyfit(g["year"], y, 1)
        else:
            b, a = 0.0, float(np.mean(y))
        y_end = int(g["year"].max())
        st[c] = (a, b, y_end, a + b * y_end)  # fitted value at the last training year
    return st, cfg["phi"]


def _damped_steps(h, phi):
    h = np.asarray(h, float)
    if phi == 1.0:
        return h
    return np.array([sum(phi ** j for j in range(1, int(k) + 1)) for k in h])


def m1_predict(st, frame):
    st, phi = st
    out = []
    for c, y in zip(frame["country"], frame["year"]):
        a, b, y0, f0 = st[c]
        out.append(f0 + b * _damped_steps([y - y0], phi)[0])
    return np.array(out)


# ---------------------------------------------------------------- M2 Holt linear (fixed smoothing params)
def m2_fit(train, cfg):
    st = {}
    a, bta = cfg["alpha"], cfg["beta"]
    for c, g in train.groupby("country"):
        g = g.sort_values("year")
        y = elogit(g["R"], g["N"])
        lvl, tr = y[0], (y[1] - y[0]) if len(y) > 1 else 0.0
        for v in y[1:]:
            new = a * v + (1 - a) * (lvl + tr)
            tr = bta * (new - lvl) + (1 - bta) * tr if bta > 0 else 0.0
            lvl = new
        st[c] = (lvl, tr, int(g["year"].max()))
    return st


def m2_predict(st, frame):
    return np.array([st[c][0] + st[c][1] * (y - st[c][2]) for c, y in zip(frame["country"], frame["year"])])


# ---------------------------------------------------------------- M3/M5/M6 two-way FE binomial GLM
def _design(df, terms, countries, years):
    X = pd.DataFrame(index=df.index)
    for t in terms:
        X[t] = df[t].astype(float)
    for c in countries[1:]:
        X[f"c_{c}"] = (df["country"] == c).astype(float)
    for y in years[1:]:
        X[f"y_{y}"] = (df["year"] == y).astype(float)
    X.insert(0, "const", 1.0)
    return X


def fe_fit(train, cfg, terms, cov="cluster"):
    countries = sorted(train["country"].unique())
    years = sorted(train["year"].unique())
    X = _design(train, terms, countries, years)
    yv = (train["R"] / train["N"]).to_numpy(float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        mod = sm.GLM(yv, X, family=sm.families.Binomial(), var_weights=train["N"].to_numpy(float))
        if cov == "cluster":
            res = mod.fit(scale="X2", cov_type="cluster",
                          cov_kwds={"groups": pd.factorize(train["country"])[0]})
        else:
            res = mod.fit(scale="X2")
    yeff = {years[0]: 0.0}
    yeff.update({y: res.params[f"y_{y}"] for y in years[1:]})
    return {"res": res, "countries": countries, "years": years, "terms": terms, "yeff": yeff,
            "k": cfg.get("k", 3), "phi": cfg.get("phi", 1.0)}


def _year_effect(st, y):
    ys, ye = st["years"], st["yeff"]
    last = ys[-1]
    if y <= last:
        return ye.get(y, 0.0)
    k = min(st["k"], len(ys) - 1)
    slope = (ye[last] - ye[ys[-1 - k]]) / k if k > 0 else 0.0
    return ye[last] + slope * _damped_steps([y - last], st["phi"])[0]


def fe_predict(st, frame):
    p = st["res"].params
    eta = np.full(len(frame), p["const"])
    for t in st["terms"]:
        eta = eta + p[t] * frame[t].to_numpy(float)
    eta = eta + np.array([p.get(f"c_{c}", 0.0) for c in frame["country"]])
    eta = eta + np.array([_year_effect(st, y) for y in frame["year"]])
    return eta


# ---------------------------------------------------------------- M4 gradient boosting (recursive)
FEATS = ["lag_y", "x", "x_l1", "x_l2", "year"]


def _gb_frame(df):
    df = df.sort_values(["country", "year"]).copy()
    df["y"] = elogit(df["R"], df["N"])
    df["lag_y"] = df.groupby("country")["y"].shift(1)
    return df


def m4_fit(train, cfg, seed=0):
    d = _gb_frame(train).dropna(subset=["lag_y"])
    cats = sorted(train["country"].unique())
    Xc = pd.get_dummies(pd.Categorical(d["country"], categories=cats), prefix="c").astype(float)
    X = pd.concat([d[FEATS].reset_index(drop=True), Xc.reset_index(drop=True)], axis=1)
    m = HistGradientBoostingRegressor(random_state=seed, **cfg).fit(X, d["y"].to_numpy())
    last = _gb_frame(train).groupby("country").tail(1)
    return {"m": m, "cats": cats, "last": dict(zip(last["country"], zip(last["year"], last["y"])))}


def m4_predict(st, frame):
    out = np.empty(len(frame))
    f = frame.reset_index(drop=True)
    for c, g in f.sort_values("year").groupby("country"):
        y0, prev = st["last"][c]
        for i, r in g.iterrows():
            row = {"lag_y": prev, "x": r["x"], "x_l1": r["x_l1"], "x_l2": r["x_l2"], "year": r["year"]}
            X = pd.DataFrame([row])
            for cc in st["cats"]:
                X[f"c_{cc}"] = float(cc == c)
            pred = float(st["m"].predict(X)[0])
            out[i] = pred
            prev = pred
    return out


MODELS = {
    "M0": (m0_fit, m0_predict),
    "M1": (m1_fit, m1_predict),
    "M2": (m2_fit, m2_predict),
    "M3": (lambda tr, cfg: fe_fit(tr, cfg, []), fe_predict),
    "M4": (m4_fit, m4_predict),
    "M5": (lambda tr, cfg: fe_fit(tr, cfg, DL_TERMS), fe_predict),
    "M6": (lambda tr, cfg: fe_fit(tr, cfg, ASYM_TERMS), fe_predict),
}
