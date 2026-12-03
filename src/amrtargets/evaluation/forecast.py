"""Analysis C: rolling-origin tuning on development data, and conditional forecast evaluation.

Prediction intervals for every model are normal intervals on the logit scale whose standard deviation is the
horizon-specific SD of logit-scale errors in the inner rolling-origin validation (horizons beyond those observed are
scaled by sqrt(h)); no bias correction; same rule for all models (PREREGISTRATION Deviations).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.special import gammaln

from ..models.models import GRIDS, MODELS, elogit, expit

INNER_ORIGINS = (2013, 2014, 2015, 2016)
INNER_H = 3
GH_Z, GH_W = np.polynomial.hermite_e.hermegauss(30)
GH_W = GH_W / GH_W.sum()


def _fit_predict(name, cfg, train, frame, seed=0):
    fit, pred = MODELS[name]
    st = fit(train, cfg) if name != "M4" else fit(train, cfg, seed=seed)
    return pred(st, frame)


def _eligible(train, frame):
    """Forecast only countries present in training (country effects needed)."""
    return frame[frame["country"].isin(set(train["country"]))]


def inner_cv(panel_pair: pd.DataFrame, name: str, seed: int = 0) -> tuple[dict, pd.DataFrame]:
    """Pick the config with lowest mean absolute error (percentage points) over inner origins.
    Returns (best_cfg, inner errors of best cfg with horizon) for interval calibration."""
    dev = panel_pair[panel_pair["period"] == "dev"]
    best, best_mae, best_err = None, np.inf, None
    for cfg in GRIDS[name]:
        errs = []
        for o in INNER_ORIGINS:
            tr = dev[dev["year"] <= o]
            fr = _eligible(tr, dev[(dev["year"] > o) & (dev["year"] <= o + INNER_H)])
            if len(fr) == 0 or tr["country"].nunique() < 3:
                continue
            try:
                eta = _fit_predict(name, cfg, tr, fr, seed)
            except Exception:  # a config that fails to fit is skipped and counted as failed
                errs = None
                break
            e = fr[["country", "year", "R", "N"]].copy()
            e["h"] = e["year"] - o
            e["eta"] = eta
            errs.append(e)
        if not errs:
            continue
        e = pd.concat(errs)
        mae = float(np.mean(np.abs(expit(e["eta"]) - e["R"] / e["N"]))) * 100
        if mae < best_mae:
            best, best_mae, best_err = cfg, mae, e
    best_err = best_err.assign(logit_err=elogit(best_err["R"], best_err["N"]) - best_err["eta"])
    return best, best_err


def interval_scale(inner_err: pd.DataFrame) -> dict:
    """Horizon-specific SD of logit errors (horizons beyond observed reuse the largest)."""
    s = inner_err.groupby("h")["logit_err"].std().to_dict()
    return s


def _sigma(scales, h):
    hs = sorted(scales)
    return scales[h] if h in scales else scales[hs[-1]] * np.sqrt(h / hs[-1])


def log_score(R, N, eta, sigma):
    """Binomial log predictive density with logit-normal mixing (Gauss-Hermite)."""
    R, N = float(R), float(N)
    p = expit(eta + sigma * GH_Z)
    p = np.clip(p, 1e-12, 1 - 1e-12)
    lc = gammaln(N + 1) - gammaln(R + 1) - gammaln(N - R + 1)
    return float(np.log(np.sum(GH_W * np.exp(lc + R * np.log(p) + (N - R) * np.log1p(-p)))))


def evaluate(train, frame, name, cfg, scales, seed=0) -> pd.DataFrame:
    """Forecast `frame` from `train`; return per-row predictions, errors, interval hits, log score."""
    fr = _eligible(train, frame).copy()
    eta = _fit_predict(name, cfg, train, fr, seed)
    origin = int(train["year"].max())
    fr["h"] = fr["year"] - origin
    fr["eta"] = eta
    fr["pred_p"] = expit(eta)
    fr["obs_p"] = fr["R"] / fr["N"]
    fr["abs_err_pp"] = np.abs(fr["pred_p"] - fr["obs_p"]) * 100
    sig = np.array([_sigma(scales, h) for h in fr["h"]])
    for lev, z in ((80, 1.2816), (95, 1.96)):
        lo, hi = expit(eta - z * sig), expit(eta + z * sig)
        fr[f"cover{lev}"] = ((fr["obs_p"] >= lo) & (fr["obs_p"] <= hi)).astype(int)
    fr["log_score"] = [log_score(r, n, e, s) for r, n, e, s in zip(fr["R"], fr["N"], eta, sig)]
    fr["model"] = name
    return fr
