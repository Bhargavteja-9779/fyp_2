#!/usr/bin/env python3
"""Run all pre-registered analyses (PREREGISTRATION.md).

    python run_all.py --mode quick            # synthetic data, every code path, CPU, minutes
    python run_all.py --mode full             # real data, development analyses only
    python run_all.py --mode full --release --reason "pre-registered release run 1"
                                              # additionally evaluates the LOCKED test periods

Runs are written to results/runs/<experiment>/<config_hash>/seed_<k>/ with config.yaml, metrics.json,
predictions.csv, log.txt, env.json and DONE; finished runs are skipped (--resume is the default).
Every locked-test access is appended to results/test_access_log.csv.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import subprocess
import sys
import time

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
from amrtargets.data.load import PAIRS, PRIMARY, SECONDARY, load_ears, load_esac, synthetic_panel
from amrtargets.evaluation.forecast import evaluate, inner_cv, interval_scale
from amrtargets.models.models import ASYM_TERMS, DL_TERMS, elogit
from amrtargets.preprocessing.panel import DEV_END, build_panel
from amrtargets.statistics import association as A

ROOT = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(ROOT, "results", "runs")
ACCESS_LOG = os.path.join(ROOT, "results", "test_access_log.csv")


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def env_info():
    import sklearn
    import statsmodels
    return {"python": sys.version.split()[0], "platform": platform.platform(), "machine": platform.machine(),
            "cpu_count": os.cpu_count(), "device": "cpu", "numpy": np.__version__, "pandas": pd.__version__,
            "statsmodels": statsmodels.__version__, "sklearn": sklearn.__version__, "commit": git_commit()}


def run_dir(exp, cfg, seed):
    """Quick-mode (synthetic) runs go to results/quick_runs/ (not tracked); real-data runs to results/runs/."""
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:10]
    base = os.path.join(ROOT, "results", "quick_runs") if cfg.get("mode") == "quick" else RUNS
    return os.path.join(base, exp, h, f"seed_{seed}")


def save_run(d, cfg, metrics, preds, log_lines, t0):
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "config.yaml"), "w") as f:
        yaml.safe_dump(cfg, f, sort_keys=True)
    metrics["runtime_s"] = round(time.time() - t0, 2)
    with open(os.path.join(d, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2, default=float)
    (preds if preds is not None else pd.DataFrame()).to_csv(os.path.join(d, "predictions.csv"), index=False)
    with open(os.path.join(d, "log.txt"), "w") as f:
        f.write("\n".join(log_lines) + "\n")
    with open(os.path.join(d, "env.json"), "w") as f:
        json.dump(env_info(), f, indent=2)
    open(os.path.join(d, "DONE"), "w").close()


def log_test_access(exp, reason, mode):
    new = not os.path.exists(ACCESS_LOG)
    os.makedirs(os.path.dirname(ACCESS_LOG), exist_ok=True)
    with open(ACCESS_LOG, "a") as f:
        if new:
            f.write("time_utc,commit,experiment,method_version,mode,reason\n")
        f.write(f"{dt.datetime.now(dt.UTC).isoformat()},{git_commit()},{exp},amrtargets-0.1.0,{mode},\"{reason}\"\n")


def strip_state(o):
    return {k: v for k, v in o.items() if not k.startswith("_")}


# ------------------------------------------------------------------------------------------------
def load_data(mode, indicator="J01_total"):
    if mode == "quick":
        ears, cons = synthetic_panel()
    else:
        ears, cons = load_ears(), load_esac(indicator=indicator)
    return ears, cons


def exp_assoc(mode, args, pairs, n_boot):
    """Analyses A and B on development data (2005-2019)."""
    ears, cons = load_data(mode)
    panel, flow = build_panel(ears, cons)
    for pair in pairs:
        cfg = {"exp": "assoc", "mode": mode, "pair": pair, "n_boot": n_boot, "period": "dev", "lags": 2}
        d = run_dir("assoc", cfg, 0)
        if os.path.exists(os.path.join(d, "DONE")) and args.resume:
            continue
        t0 = time.time()
        df = panel[(panel["pair"] == pair) & (panel["period"] == "dev")]
        if df["country"].nunique() < 3:
            continue
        a = A.fit_assoc(df, DL_TERMS)
        b = A.fit_assoc(df, ASYM_TERMS)
        boot = A.cluster_bootstrap(df, DL_TERMS, n_boot, 20261201, A.beta_cum_from_state)
        ok = boot[~np.isnan(boot)]
        a["beta_cum_boot"] = {"lo": float(np.percentile(ok, 2.5)), "hi": float(np.percentile(ok, 97.5)),
                              "n_ok": len(ok), "p_le0": float(np.mean(ok <= 0))}
        m = {"pair": pair, "flow": flow, "symmetric": strip_state(a), "asymmetric": strip_state(b),
             "countries": sorted(df["country"].unique().tolist())}
        save_run(d, cfg, m, None, [f"{pair}: rows={len(df)}"], t0)
        print(f"[assoc] {pair}: beta_cum={a['beta_cum']['est']:.3f} boot95=({a['beta_cum_boot']['lo']:.3f},"
              f"{a['beta_cum_boot']['hi']:.3f})", flush=True)


def exp_scenario(mode, args, pairs, n_boot):
    """Analysis E (development fit; base year 2019)."""
    ears, cons = load_data(mode)
    panel, _ = build_panel(ears, cons)
    for pair in [p for p in pairs if p in A.TARGETS]:
        for model, terms in (("symmetric", DL_TERMS), ("asymmetric", ASYM_TERMS)):
            cfg = {"exp": "scenario", "mode": mode, "pair": pair, "model": model, "n_boot": n_boot}
            d = run_dir("scenario", cfg, 0)
            if os.path.exists(os.path.join(d, "DONE")) and args.resume:
                continue
            t0 = time.time()
            df = panel[(panel["pair"] == pair) & (panel["period"] == "dev")]
            st = A.fe_fit(df, {}, terms)
            eu, tab = A.scenario_change(st, df, terms=terms)
            eu_pop, _ = A.scenario_change(st, df, terms=terms, weights="equal")
            req = A.required_reduction(st, df, A.TARGETS[pair], terms=terms)
            bs = A.cluster_bootstrap(df, terms, n_boot, 20261201,
                                     lambda s, bd, terms=terms: A.scenario_change(s, bd, terms=terms)[0])
            br = A.cluster_bootstrap(df, terms, max(n_boot // 4, 10), 20261203,
                                     lambda s, bd, pair=pair, terms=terms: A.required_reduction(s, bd, A.TARGETS[pair], terms=terms))
            ok = bs[~np.isnan(bs)]
            tgt = A.TARGETS[pair]
            lo, hi = float(np.percentile(ok, 2.5)), float(np.percentile(ok, 97.5))
            verdict = "coherent" if hi <= tgt else ("incoherent" if lo > tgt else "indeterminate")
            m = {"pair": pair, "model": model, "target": tgt, "eu_change": eu, "eu_change_equal_w": eu_pop,
                 "eu_change_boot": {"lo": lo, "hi": hi, "n_ok": len(ok), "p_meets_target": float(np.mean(ok <= tgt))},
                 "verdict": verdict, "required_reduction": req,
                 "required_reduction_boot": {"median": float(np.nanmedian(br)) if np.any(~np.isnan(br)) else None,
                                             "lo": float(np.nanpercentile(br, 2.5)) if np.any(~np.isnan(br)) else None,
                                             "hi": float(np.nanpercentile(br, 97.5)) if np.any(~np.isnan(br)) else None,
                                             "share_nan_unreachable": float(np.mean(np.isnan(br))),
                                             "share_within_20pct": float(np.mean(br >= -0.20))},
                 "n_countries": len(tab)}
            save_run(d, cfg, m, tab, [f"{pair} {model}: EU change {eu:.4f}"], t0)
            print(f"[scenario] {pair} {model}: EU change {eu:+.3%} (95% {lo:+.3%},{hi:+.3%}) target {tgt:+.0%} "
                  f"-> {verdict}; required {req}", flush=True)


SENS = {
    "lags01": {"max_lag": 1}, "lags04": {"max_lag": 4}, "level_exposure": {"level": True},
    "community": {"indicator": "J01_community"}, "hospital": {"indicator": "J01_hospital"},
    "country_trends": {"country_trends": True}, "y2011": {"year_min": 2011}, "min100": {"min_isolates": 100},
    "leads_placebo": {"leads": True}, "permutation": {"permute": 999}, "gdp": {"gdp": True},
    # class-specific exposure (pre-registered mapping, PREREGISTRATION Analysis F)
    "class_J01D": {"indicator": "J01D_community", "pairs": ["3GCREC", "CRKP", "3GCRKP"]},
    "class_J01M": {"indicator": "J01M_community", "pairs": ["FQREC"]},
    "class_J01C": {"indicator": "J01C_community", "pairs": ["MRSA"]},
    "class_J01F": {"indicator": "J01F_community", "pairs": ["MRSA"]},
    # added after review (R01-2, R02-4; post hoc): classes implicated for MRSA in prior studies
    "class_J01D_mrsa": {"indicator": "J01D_community", "pairs": ["MRSA"]},
    "class_J01M_mrsa": {"indicator": "J01M_community", "pairs": ["MRSA"]},
    # exploratory (not pre-registered): hospital carbapenem use for carbapenem resistance
    "explor_J01DH": {"indicator": "J01DH_hospital", "pairs": ["CRKP", "CRPA", "CRACI"]},
}


def exp_sensitivity(mode, args, pairs, n_boot):
    from amrtargets.preprocessing.panel import build_panel as bp
    for name, s in SENS.items():
        for pair in pairs:
            if "pairs" in s and pair not in s["pairs"]:
                continue
            cfg = {"exp": "sens", "mode": mode, "pair": pair, "sens": name, **s}
            d = run_dir("sens", cfg, 0)
            if os.path.exists(os.path.join(d, "DONE")) and args.resume:
                continue
            t0 = time.time()
            try:
                ears, cons = load_data(mode, s.get("indicator", "J01_total"))
            except Exception as e:  # indicator not available
                save_run(d, cfg, {"pair": pair, "sens": name, "status": f"unavailable: {e}"}, None, [], t0)
                continue
            if s.get("level"):
                cons = cons.assign(ddd=np.exp(cons["ddd"] / cons["ddd"].mean()))  # x = ddd / mean(ddd)
            L = s.get("max_lag", 2)
            panel, _ = bp(ears, cons, max_lag=L, min_isolates=s.get("min_isolates", 30),
                          year_min=s.get("year_min", 2005))
            df = panel[(panel["pair"] == pair) & (panel["period"] == "dev")].copy()
            if df["country"].nunique() < 3:
                save_run(d, cfg, {"pair": pair, "sens": name, "status": "too few countries"}, None, [], t0)
                continue
            terms = ["x"] + [f"x_l{lag}" for lag in range(1, L + 1)]
            if s.get("leads"):
                df = df.dropna(subset=["x_f1", "x_f2"])
                terms = terms + ["x_f1", "x_f2"]
            if s.get("gdp"):
                from amrtargets.data.load import load_gdp
                df = df.merge(load_gdp(), on=["country", "year"], how="left").dropna(subset=["lgdp"])
                terms = terms + ["lgdp"]
            if s.get("country_trends"):
                for c in sorted(df["country"].unique())[1:]:
                    df[f"tr_{c}"] = (df["country"] == c) * (df["year"] - 2012.0)
                terms = terms + [f"tr_{c}" for c in sorted(df["country"].unique())[1:]]
            st = A.fe_fit(df, {}, terms)
            lag_terms = [t for t in terms if t == "x" or t.startswith("x_l")]
            res = {"pair": pair, "sens": name, "n_rows": len(df), "n_countries": int(df["country"].nunique()),
                   "beta_cum": A.lincomb(st["res"], lag_terms)}
            if s.get("leads"):
                res["beta_leads"] = A.lincomb(st["res"], ["x_f1", "x_f2"])
            if s.get("permute"):
                rng = np.random.default_rng(20261202)
                obs = res["beta_cum"]["est"]
                cs = df["country"].unique()
                perm = []
                nperm = s["permute"] if mode == "full" else 19
                xcols = ["x", "x_l1", "x_l2"]
                for _ in range(nperm):
                    mapping = dict(zip(cs, rng.permutation(cs)))
                    src = df.set_index(["country", "year"])[xcols]
                    pdf = df.copy()
                    keys = list(zip(pdf["country"].map(mapping), pdf["year"]))
                    vals = src.reindex(keys).to_numpy()
                    pdf[xcols] = vals
                    pdf = pdf.dropna(subset=xcols)
                    try:
                        perm.append(sum(A.fe_fit(pdf, {}, DL_TERMS, cov="none")["res"].params[t] for t in DL_TERMS))
                    except Exception:
                        pass
                perm = np.array(perm)
                res["permutation"] = {"n": len(perm), "p_two_sided": float((np.sum(np.abs(perm) >= abs(obs)) + 1) / (len(perm) + 1))}
            save_run(d, cfg, res, None, [], t0)
        print(f"[sens] {name} done", flush=True)


def exp_loo(mode, args, pairs, n_boot):
    ears, cons = load_data(mode)
    panel, _ = build_panel(ears, cons)
    for pair in pairs:
        cfg = {"exp": "loo", "mode": mode, "pair": pair}
        d = run_dir("loo", cfg, 0)
        if os.path.exists(os.path.join(d, "DONE")) and args.resume:
            continue
        t0 = time.time()
        df = panel[(panel["pair"] == pair) & (panel["period"] == "dev")]
        rows = []
        for c in sorted(df["country"].unique()):
            st = A.fe_fit(df[df["country"] != c], {}, DL_TERMS)
            rows.append({"left_out": c, "beta_cum": A.lincomb(st["res"], DL_TERMS)["est"]})
        t = pd.DataFrame(rows)
        save_run(d, cfg, {"pair": pair, "min": float(t.beta_cum.min()), "max": float(t.beta_cum.max())}, t, [], t0)
    print("[loo] done", flush=True)


def exp_devcv(mode, args, pairs, n_boot):
    """Inner rolling-origin tuning for M0-M6 (development data only); stores best configs + scales."""
    ears, cons = load_data(mode)
    panel, _ = build_panel(ears, cons)
    for pair in pairs:
        for name in ("M0", "M1", "M2", "M3", "M4", "M5", "M6"):
            seeds = range(2) if name == "M4" else range(1)
            for seed in seeds:
                cfg = {"exp": "devcv", "mode": mode, "pair": pair, "model": name}
                d = run_dir("devcv", cfg, seed)
                if os.path.exists(os.path.join(d, "DONE")) and args.resume:
                    continue
                t0 = time.time()
                pp = panel[panel["pair"] == pair]
                best, err = inner_cv(pp, name, seed=seed)
                mae = float(np.mean(np.abs(1 / (1 + np.exp(-err["eta"])) - err["R"] / err["N"]))) * 100
                save_run(d, cfg, {"pair": pair, "model": name, "best_cfg": best, "inner_mae_pp": mae,
                                  "scales": {int(k): float(v) for k, v in interval_scale(err).items()}},
                         err, [], t0)
        print(f"[devcv] {pair} done", flush=True)


def load_devcv(mode, pair, name, seed):
    cfg = {"exp": "devcv", "mode": mode, "pair": pair, "model": name}
    with open(os.path.join(run_dir("devcv", cfg, seed), "metrics.json")) as f:
        m = json.load(f)
    return m["best_cfg"], {int(k): v for k, v in m["scales"].items()}


def exp_release_test(mode, args, pairs, n_boot):
    """Analysis C locked test: fit on 2005-2019, forecast 2020-2024 (conditional on observed consumption)."""
    if not args.release or not args.reason:
        print("[release_test] REFUSED: locked test needs --release and --reason", flush=True)
        return
    log_test_access("release_test", args.reason, mode)
    ears, cons = load_data(mode)
    panel, _ = build_panel(ears, cons)
    for pair in pairs:
        pp = panel[panel["pair"] == pair]
        train, test = pp[pp["year"] <= DEV_END], pp[pp["year"] > DEV_END]
        for name in ("M0", "M1", "M2", "M3", "M4", "M5", "M6"):
            seeds = range(2) if name == "M4" else range(1)
            for seed in seeds:
                cfg = {"exp": "release_test", "mode": mode, "pair": pair, "model": name}
                d = run_dir("release_test", cfg, seed)
                if os.path.exists(os.path.join(d, "DONE")) and args.resume:
                    continue
                t0 = time.time()
                best, scales = load_devcv(mode, pair, name, seed)
                ev = evaluate(train, test, name, best, scales, seed=seed)
                m = {"pair": pair, "model": name, "cfg": best, "n": len(ev),
                     "mae_pp": float(ev["abs_err_pp"].mean()),
                     "wmae_pp": float(np.average(ev["abs_err_pp"], weights=ev["N"])),
                     "cover80": float(ev["cover80"].mean()), "cover95": float(ev["cover95"].mean()),
                     "mean_log_score": float(ev["log_score"].mean())}
                save_run(d, cfg, m, ev, [], t0)
        print(f"[release_test] {pair} done", flush=True)


def exp_glass(mode, args, pairs, n_boot):
    """Analysis D (external, locked): non-EU WHO GLASS replication and 2022-2023 holdout."""
    if mode != "full":
        return
    if not args.release or not args.reason:
        print("[glass] REFUSED: external validation needs --release and --reason", flush=True)
        return
    from amrtargets.data.glass import load_glass
    from amrtargets.evaluation.forecast import evaluate as ev_fn
    log_test_access("glass", args.reason, mode)
    terms = ["x", "x_l1"]
    for pair in ("MRSA", "3GCREC"):
        cfg = {"exp": "glass", "mode": mode, "pair": pair, "n_boot": n_boot}
        d = run_dir("glass", cfg, 0)
        if os.path.exists(os.path.join(d, "DONE")) and args.resume:
            continue
        t0 = time.time()
        g = load_glass(pair)
        a = A.fit_assoc(g, terms)
        boot = A.cluster_bootstrap(g, terms, n_boot, 20261201, A.beta_cum_from_state)
        ok = boot[~np.isnan(boot)]
        a["beta_cum_boot"] = {"lo": float(np.percentile(ok, 2.5)), "hi": float(np.percentile(ok, 97.5)), "n_ok": int(len(ok))}
        tr, te = g[g["year"] <= 2021], g[g["year"] >= 2022]
        hold = {}
        preds = []
        from amrtargets.models import models as M
        fixed = {"M0": ("M0", {}), "M1": ("M1", {"window": 5, "phi": 1.0}), "M3": ("M3", {"k": 3, "phi": 1.0})}
        for lab, (name, c) in fixed.items():
            e = ev_fn(tr, te, name, c, {1: 0.3, 2: 0.4})
            hold[lab] = {"mae_pp": float(e["abs_err_pp"].mean()), "n": int(len(e))}
            preds.append(e)
        M.MODELS["M5g"] = (lambda trn, c: M.fe_fit(trn, c, terms), M.fe_predict)
        e = ev_fn(tr, te, "M5g", {"k": 3, "phi": 1.0}, {1: 0.3, 2: 0.4})
        hold["M5"] = {"mae_pp": float(e["abs_err_pp"].mean()), "n": int(len(e))}
        preds.append(e)
        m = {"pair": pair, "n_rows": int(len(g)), "n_countries": int(g["country"].nunique()),
             "countries": sorted(g["country"].unique().tolist()), "assoc": strip_state(a), "holdout": hold}
        save_run(d, cfg, m, pd.concat(preds), [], t0)
        print(f"[glass] {pair}: beta_cum={a['beta_cum']['est']:.3f} holdout={hold}", flush=True)


def exp_a1(mode, args, pairs, n_boot):
    """PREREGISTRATION Amendment A1 (post hoc): required coefficient, multiverse, reconciliation, nested forecast
    comparison, and previously pre-registered analyses not yet run."""
    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.data.load import load_gdp  # noqa: F401
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a1", "mode": mode, "version": 1}
    d = run_dir("a1", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a1/a2] REFUSED: uses 2020-2024 outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    prim = [p for p in ("MRSA", "3GCREC", "CRKP") if p in pairs]
    # A1.1 required coefficient + estimate comparison
    for p in prim:
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        st = A.fe_fit(df, {}, DL_TERMS)
        bstar = RB.required_beta(st, df, A.TARGETS[p])
        est = A.lincomb(st["res"], DL_TERMS)
        ti = RB.t_inference(est["est"], est["se"], df["country"].nunique())
        verdict = "supported" if ti["lo"] >= bstar else ("contradicted" if ti["hi"] < bstar else "not determinable")
        out[f"required.{p}"] = {"beta_star": bstar, "beta_cum": ti["est"], "lo_t": ti["lo"], "hi_t": ti["hi"],
                                "p_t": ti["p"], "df": ti["df"], "verdict": verdict}
    # A1.2 multiverse
    class_map = {"MRSA": ["J01C_community", "J01F_community"], "3GCREC": ["J01D_community"], "CRKP": ["J01D_community"]}
    rows = []
    for p in prim:
        prim_keys = set(map(tuple, panel[(panel["pair"] == p) & (panel["period"] == "dev")][["country", "year"]].to_numpy()))
        expos = ["J01_total", "J01_community", "J01_hospital"] + class_map.get(p, [])
        cls = {}
        for ex in expos:
            try:
                e2, c2 = load_data(mode, ex)
            except Exception:
                continue
            pe, _ = bp(e2, c2)
            cls[ex] = pe[(pe["pair"] == p) & (pe["period"] == "dev")]
        class_keys = set()
        for ex in class_map.get(p, []):
            if ex in cls:
                class_keys |= set(map(tuple, cls[ex][["country", "year"]].to_numpy()))
        for ex, pe in cls.items():
            for sample, keys in (("primary", prim_keys), ("class_rows", class_keys)):
                if not keys:
                    continue
                sub = pe[[tuple(k) in keys for k in pe[["country", "year"]].to_numpy()]]
                for lags in (["x", "x_l1"], ["x", "x_l1", "x_l2"]):
                    for est_name in ("fe_w", "fe_uw", "fe_trend", "fd"):
                        if sub["country"].nunique() < 5:
                            continue
                        try:
                            r = RB.fit_spec(sub, lags, est_name)
                        except Exception as e:  # report failed specs explicitly
                            r = {"est": np.nan, "error": str(e)[:80]}
                        rows.append({"pair": p, "exposure": ex, "sample": sample, "lags": len(lags) - 1,
                                     "estimator": est_name, **{k: r.get(k) for k in ("est", "se", "lo", "hi", "p", "G", "n")}})
    mv = pd.DataFrame(rows)
    for p in prim:
        m = mv[(mv["pair"] == p) & mv["est"].notna()]
        bstar = out[f"required.{p}"]["beta_star"]
        out[f"multiverse.{p}"] = {"n_specs": int(len(m)), "share_pos": float((m["est"] > 0).mean()),
                                  "share_ci_above0": float((m["lo"] > 0).mean()), "share_ci_below0": float((m["hi"] < 0).mean()),
                                  "share_ci_above_bstar": float((m["lo"] >= bstar).mean()),
                                  "share_est_above_bstar": float((m["est"] >= bstar).mean()),
                                  "min": float(m["est"].min()), "max": float(m["est"].max()), "median": float(m["est"].median())}
    # A1.3 reconciliation with Toprak Tuncer 2026 (MRSA) - uses 2020-2023 outcome data
    log_test_access("a1_reconciliation", "Amendment A1.3 reconciliation with Toprak Tuncer 2026 (association, 2013-2023)", mode)
    e = ears[ears["pair"] == "MRSA"].merge(cons, on=["country", "year"])
    e = e[(e["N"] >= 30) & (e["country"] != "LI")].copy()
    e["pct"] = 100 * e["R"] / e["N"]
    e["y_logit"] = elogit(e["R"], e["N"])
    e["x"] = np.log(e["ddd"])
    steps = []
    s0 = e[(e["year"] >= 2013) & (e["year"] <= 2023)]
    steps.append(("S0 their spec: %R ~ DDD, TWFE, OLS, 2013-2023", RB.fit_linear_twfe(s0, "pct", ["ddd"])))
    s1 = e[(e["year"] >= 2005) & (e["year"] <= 2019)]
    steps.append(("S1 + years 2005-2019", RB.fit_linear_twfe(s1, "pct", ["ddd"])))
    s1p = panel[(panel["pair"] == "MRSA") & (panel["period"] == "dev")].copy()
    s1p["pct"] = 100 * s1p["R"] / s1p["N"]
    s1p["y_logit"] = elogit(s1p["R"], s1p["N"])
    steps.append(("S2 + primary sample (lags available, >=8 dev years)", RB.fit_linear_twfe(s1p, "pct", ["ddd"])))
    steps.append(("S3 + logit outcome", RB.fit_linear_twfe(s1p, "y_logit", ["ddd"])))
    steps.append(("S4 + log exposure", RB.fit_linear_twfe(s1p, "y_logit", ["x"])))
    steps.append(("S5 + lags 0-2", RB.fit_linear_twfe(s1p, "y_logit", DL_TERMS)))
    steps.append(("S6 + binomial weights (primary model)", RB.fit_spec(s1p, DL_TERMS, "fe_w")))
    out["reconcile"] = {k: {"est": v["est"], "lo": v["lo"], "hi": v["hi"], "p": v["p"], "G": v["G"], "n": v["n"]} for k, v in steps}
    # also S0 with log exposure and logit, same years (isolates the period effect)
    out["reconcile_extra"] = {"S0b their years, our model (logit, log, lags 0-2, weights)":
                              RB.fit_spec(panel_full_years(ears, cons, 2013, 2023), DL_TERMS, "fe_w")}
    # A1.4 nested forecast comparison from released predictions
    nest = {}
    for p in pairs:
        preds = {}
        for mod in ("M3", "M5", "M6"):
            c = {"exp": "release_test", "mode": mode, "pair": p, "model": mod}
            f = os.path.join(run_dir("release_test", c, 0), "predictions.csv")
            if os.path.exists(f):
                preds[mod] = pd.read_csv(f)
        if len(preds) < 3:
            continue
        for mod in ("M5", "M6"):
            for lab, yrs in (("all", range(2020, 2025)), ("2022_2024", range(2022, 2025))):
                j = preds[mod][["country", "year", "abs_err_pp"]].merge(preds["M3"][["country", "year", "abs_err_pp"]],
                                                                       on=["country", "year"], suffixes=("_m", "_b"))
                j = j[j["year"].isin(yrs)]
                j["diff"] = j["abs_err_pp_m"] - j["abs_err_pp_b"]
                rng = np.random.default_rng(20261201)
                cs = j["country"].unique()
                gg = {c: x["diff"].to_numpy() for c, x in j.groupby("country")}
                bs = [np.mean(np.concatenate([gg[c] for c in rng.choice(cs, len(cs))])) for _ in range(1999)]
                nest[f"{p}.{mod}_vs_M3.{lab}"] = {"diff_pp": float(j["diff"].mean()), "lo": float(np.percentile(bs, 2.5)),
                                                  "hi": float(np.percentile(bs, 97.5)), "n": int(len(j)),
                                                  "mae_model": float(j["abs_err_pp_m"].mean()), "mae_m3": float(j["abs_err_pp_b"].mean())}
    out["nested"] = nest
    # A1.5 previously pre-registered, not yet run
    flags = pd.read_csv(os.path.join(DROOT, "data", "derived", "esac_exposure_machine.csv"))
    flags = flags[flags["indicator"] == "J01_total"]
    excl = sorted(flags[flags["flag"].fillna("").str.contains("total-care|reimbursement", regex=True)]["country_code"].unique())
    extra = {"excluded_total_care_or_reimbursement": excl}
    for p in prim:
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        r = RB.fit_spec(df[~df["country"].isin(excl)], DL_TERMS, "fe_w")
        extra[f"excl_totalcare.{p}"] = {k: r[k] for k in ("est", "lo", "hi", "p", "G", "n")}
    df = panel[(panel["pair"] == "CRKP") & (panel["year"] <= 2018)]
    r = RB.fit_spec(df, DL_TERMS, "fe_w")
    extra["crkp_pre2019"] = {k: r[k] for k in ("est", "lo", "hi", "p", "G", "n")}
    pop = pd.read_csv(os.path.join(DROOT, "data", "raw", "owid", "population.csv"))
    from amrtargets.data.load import ISO3_TO_ECDC
    pop = pop[(pop["year"] == 2019) & pop["code"].isin(ISO3_TO_ECDC)]
    popw = pd.Series(pop["population_historical"].to_numpy(float), index=pop["code"].map(ISO3_TO_ECDC))
    for p in prim:
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        st = A.fe_fit(df, {}, DL_TERMS)
        eu_pop, _ = RB.pct_change_scenario(st, df, popw)
        dff = panel[panel["pair"] == p]
        stf = A.fe_fit(dff, {}, DL_TERMS)
        eu_full, _ = A.scenario_change(stf, dff)
        bfull = A.lincomb(stf["res"], DL_TERMS)
        extra[f"scenario_extra.{p}"] = {"popweighted_pct": 100 * eu_pop, "fullperiod_pct": 100 * eu_full,
                                        "fullperiod_beta": bfull["est"], "fullperiod_lo": bfull["lo"], "fullperiod_hi": bfull["hi"]}
    out["extra"] = extra
    save_run(d, cfg, out, mv, [f"multiverse specs: {len(mv)}"], t0)
    print("[a1] done", json.dumps({k: v for k, v in out.items() if k.startswith(("required", "multiverse"))}, default=float)[:1500], flush=True)


def panel_full_years(ears, cons, y0, y1):
    from amrtargets.preprocessing.panel import add_exposure_terms
    e = ears[(ears["pair"] == "MRSA") & (ears["year"] >= y0) & (ears["year"] <= y1) & (ears["N"] >= 30) & (ears["country"] != "LI")]
    x = add_exposure_terms(cons)
    return e.merge(x, on=["country", "year"]).dropna(subset=DL_TERMS)


def exp_a2(mode, args, pairs, n_boot):
    """PREREGISTRATION Amendment A2 (post hoc, after R04-R07)."""
    import statsmodels.api as sm
    from scipy import stats as sst

    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a2", "mode": mode, "version": 1}
    d = run_dir("a2", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a1/a2] REFUSED: uses 2020-2024 outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    panel4, _ = bp(ears, cons, max_lag=4)
    mv = pd.read_csv(os.path.join(DROOT, "results", "multiverse_specs.csv")).dropna(subset=["est"])
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        st = A.fe_fit(df, {}, DL_TERMS)
        tgt = A.TARGETS[p]
        bs = {"primary": RB.required_beta(st, df, tgt),
              "equal_weights": RB.required_beta(st, df, tgt, weights="equal"),
              "immediate_cut": RB.required_beta(st, df, tgt, path="immediate"),
              "equal_and_immediate": RB.required_beta(st, df, tgt, weights="equal", path="immediate")}
        d4 = panel4[(panel4["pair"] == p) & (panel4["period"] == "dev")]
        t4 = ["x", "x_l1", "x_l2", "x_l3", "x_l4"]
        st4 = A.fe_fit(d4, {}, t4)
        e4 = A.lincomb(st4["res"], t4)
        ti4 = RB.t_inference(e4["est"], e4["se"], d4["country"].nunique())
        bs["lags04"] = RB.required_beta(st4, d4, tgt)
        out[f"bstar_sens.{p}"] = {**bs, "lags04_beta_cum": ti4["est"], "lags04_lo": ti4["lo"], "lags04_hi": ti4["hi"],
                                   "lags04_G": int(d4["country"].nunique()), "min_bstar": float(min(bs.values()))}
        m = mv[mv["pair"] == p]
        b0 = bs["primary"]
        out[f"mv_verdict.{p}"] = {"n": int(len(m)), "share_not_supported": float((m["hi"] < b0).mean()),
                                  "n_not_supported": int((m["hi"] < b0).sum()),
                                  "share_supported": float((m["lo"] >= b0).mean()),
                                  "n_cannot_exclude": int((m["hi"] >= b0).sum()),
                                  "share_not_supported_min_bstar": float((m["hi"] < bs["equal_and_immediate"]).mean()),
                                  "n_est_above_min_bstar": int((m["est"] >= min(bs.values())).sum())}
        ub = A.lincomb(st["res"], DL_TERMS)
        ti = RB.t_inference(ub["est"], ub["se"], df["country"].nunique())
        out[f"plain.{p}"] = {"change_at_upper_ci_pct": 100 * RB.eu_change_for_beta(st, df, max(ti["hi"], 0.0)),
                             "change_at_max_spec_pct": 100 * RB.eu_change_for_beta(st, df, max(float(m["est"].max()), 0.0)),
                             "upper_ci": ti["hi"], "max_spec": float(m["est"].max()), "target_pct": 100 * tgt}
        # long differences
        e = df.copy()
        e["y"] = elogit(e["R"], e["N"])
        ld = {}
        for y0 in (2005, 2010):
            a = e[e["year"] == y0].set_index("country")
            b = e[e["year"] == 2019].set_index("country")
            j = a[["y", "x", "N"]].join(b[["y", "x", "N"]], lsuffix="0", rsuffix="1", how="inner")
            if len(j) < 5:
                continue
            X = sm.add_constant(j["x1"] - j["x0"])
            for wlab, w in (("ols", None), ("wls", (j["N0"] + j["N1"]).to_numpy(float))):
                r_ = (sm.WLS(j["y1"] - j["y0"], X, weights=w).fit(cov_type="HC3") if w is not None
                      else sm.OLS(j["y1"] - j["y0"], X).fit(cov_type="HC3"))
                est, se = float(r_.params.iloc[1]), float(r_.bse.iloc[1])
                q = sst.t.ppf(0.975, len(j) - 2)
                ld[f"{y0}_{wlab}"] = {"est": est, "lo": est - q * se, "hi": est + q * se, "n": int(len(j))}
        out[f"longdiff.{p}"] = ld
        # weight influence
        wsum = df.groupby("country")["N"].sum().sort_values(ascending=False)
        top3 = list(wsum.index[:3])
        r3 = RB.fit_spec(df[~df["country"].isin(top3)], DL_TERMS, "fe_w")
        out[f"weights.{p}"] = {"top3": ", ".join(top3), "top3_share": float(wsum.iloc[:3].sum() / wsum.sum()),
                               "without_top3_est": r3["est"], "without_top3_lo": r3["lo"], "without_top3_hi": r3["hi"]}
    # A2.6 descriptive change 2019 -> 2024 (test-period outcomes, descriptive)
    log_test_access("a2_descriptive", "Amendment A2.6 descriptive change 2019-2024 (no model fitting)", mode)
    desc = []
    c = cons.set_index(["country", "year"])["ddd"]
    for p in ("MRSA", "3GCREC", "CRKP"):
        e = ears[(ears["pair"] == p) & (ears["N"] >= 30)].set_index(["country", "year"])
        rows = []
        for cc in sorted({k[0] for k in e.index}):
            if all(k in e.index for k in ((cc, 2019), (cc, 2024))) and all(k in c.index for k in ((cc, 2019), (cc, 2024))):
                rows.append({"pair": p, "country": cc, "dcons_pct": 100 * (c[(cc, 2024)] / c[(cc, 2019)] - 1),
                             "dres_pp": 100 * (e.loc[(cc, 2024), "p"] - e.loc[(cc, 2019), "p"])})
        t_ = pd.DataFrame(rows)
        desc.append(t_)
        if len(t_) >= 5:
            out[f"desc.{p}"] = {"n": int(len(t_)), "pearson": float(sst.pearsonr(t_["dcons_pct"], t_["dres_pp"])[0]),
                                "pearson_p": float(sst.pearsonr(t_["dcons_pct"], t_["dres_pp"])[1]),
                                "spearman": float(sst.spearmanr(t_["dcons_pct"], t_["dres_pp"])[0]),
                                "spearman_p": float(sst.spearmanr(t_["dcons_pct"], t_["dres_pp"])[1]),
                                "n_cons_fell": int((t_["dcons_pct"] < 0).sum()),
                                "n_cons_fell_20": int((t_["dcons_pct"] <= -20).sum())}
    save_run(d, cfg, out, pd.concat(desc), [], t0)
    print("[a2] done", json.dumps(out, default=float)[:2500], flush=True)


def exp_a2b(mode, args, pairs, n_boot):
    """Amendment A2.7-A2.9 (post hoc, after R05)."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a2b", "mode": mode, "version": 1}
    d = run_dir("a2b", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    pc, _ = bp(ears, cons, dev_only_contiguity=True)
    e2, comm = load_data(mode, "J01_community")
    pcm, _ = bp(e2, comm)
    pclass = {}
    for p, ind in (("MRSA", "J01C_community"), ("3GCREC", "J01D_community"), ("CRKP", "J01D_community")):
        e3, c3 = load_data(mode, ind)
        pp, _ = bp(e3, c3)
        pclass[p] = pp[(pp["pair"] == p) & (pp["period"] == "dev")]
    for p in ("MRSA", "3GCREC", "CRKP"):
        tgt = A.TARGETS[p]
        for lab, pan in (("devcontig", pc), ("community", pcm)):
            df = pan[(pan["pair"] == p) & (pan["period"] == "dev")]
            st = A.fe_fit(df, {}, DL_TERMS)
            e = A.lincomb(st["res"], DL_TERMS)
            ti = RB.t_inference(e["est"], e["se"], df["country"].nunique())
            b = RB.required_beta(st, df, tgt)
            out[f"{lab}.{p}"] = {"beta_cum": ti["est"], "lo": ti["lo"], "hi": ti["hi"], "beta_star": b,
                                 "G": int(df["country"].nunique()), "n": int(len(df)),
                                 "countries": ", ".join(sorted(df["country"].unique())),
                                 "verdict": "supported" if ti["lo"] >= b else ("not supported" if ti["hi"] < b else "not determinable")}
        df = pclass[p]
        st = A.fe_fit(df, {}, DL_TERMS)
        out[f"classsample_bstar.{p}"] = {"beta_star": RB.required_beta(st, df, tgt), "G": int(df["country"].nunique())}
    save_run(d, cfg, out, None, [], t0)
    print("[a2b] done", json.dumps(out, default=float)[:3000], flush=True)


def exp_a3(mode, args, pairs, n_boot):
    """Amendment A3 (post hoc, after R04)."""
    import statsmodels.api as sm

    from amrtargets.evaluation.forecast import evaluate as ev_fn
    from amrtargets.models.models import GRIDS
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a3", "mode": mode, "version": 1}
    d = run_dir("a3", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a3] REFUSED: uses locked test outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    log_test_access("a3_nested_shared_config", args.reason, mode)
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    # A3.1 nested comparison with shared extrapolation config
    rows = []
    for p in pairs:
        pp = panel[panel["pair"] == p]
        tr, te = pp[pp["year"] <= DEV_END], pp[pp["year"] > DEV_END]
        for c in GRIDS["M3"]:
            mae = {m: float(ev_fn(tr, te, m, c, {1: 0.3})["abs_err_pp"].mean()) for m in ("M3", "M5", "M6")}
            rows.append({"pair": p, "k": c["k"], "phi": c["phi"], **{f"mae_{m}": v for m, v in mae.items()},
                         "d5": mae["M5"] - mae["M3"], "d6": mae["M6"] - mae["M3"]})
    nt = pd.DataFrame(rows)
    for p, g in nt.groupby("pair"):
        out[f"nested_shared.{p}"] = {"d5_min": float(g["d5"].min()), "d5_max": float(g["d5"].max()),
                                     "n5_better": int((g["d5"] < 0).sum()), "d6_min": float(g["d6"].min()),
                                     "d6_max": float(g["d6"].max()), "n6_better": int((g["d6"] < 0).sum()), "n_cfg": int(len(g))}
    # A3.2 country FE + common linear trend (no year FE)
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")].copy()
        X = df[DL_TERMS].astype(float).copy()
        cs = sorted(df["country"].unique())
        for c in cs[1:]:
            X[f"c_{c}"] = (df["country"] == c).astype(float)
        X["trend"] = df["year"] - 2012.0
        X = sm.add_constant(X, has_constant="add")
        res = sm.GLM((df["R"] / df["N"]).to_numpy(float), X, family=sm.families.Binomial(),
                     var_weights=df["N"].to_numpy(float)).fit(scale="X2", cov_type="cluster",
                                                              cov_kwds={"groups": pd.factorize(df["country"])[0]})
        st = {"res": res, "terms": DL_TERMS, "yeff": {2019: float(res.params["trend"] * 7)}}
        e = A.lincomb(res, DL_TERMS)
        ti = RB.t_inference(e["est"], e["se"], len(cs))
        b = RB.required_beta(st, df, A.TARGETS[p])
        out[f"noyearfe.{p}"] = {"beta_cum": ti["est"], "lo": ti["lo"], "hi": ti["hi"], "beta_star": b,
                                "verdict": "supported" if ti["lo"] >= b else ("not supported" if ti["hi"] < b else "not determinable")}
    # A3.3 multiverse verdict among total-J01 specifications
    from amrtargets.data.load import ROOT as DROOT
    mv = pd.read_csv(os.path.join(DROOT, "results", "multiverse_specs.csv")).dropna(subset=["est"])
    import glob as _g
    a1m = json.load(open(_g.glob(os.path.join(RUNS, "a1", "*", "seed_0", "metrics.json"))[0]))
    for p in ("MRSA", "3GCREC", "CRKP"):
        b = a1m[f"required.{p}"]["beta_star"]
        m = mv[(mv["pair"] == p) & (mv["exposure"] == "J01_total")]
        out[f"mv_total.{p}"] = {"n": int(len(m)), "n_not_supported": int((m["hi"] < b).sum()),
                                "n_supported": int((m["lo"] >= b).sum()), "n_est_ge_bstar": int((m["est"] >= b).sum()),
                                "min": float(m["est"].min()), "max": float(m["est"].max())}
    save_run(d, cfg, out, nt, [], t0)
    print("[a3] done", json.dumps(out, default=float)[:3000], flush=True)


def exp_a4(mode, args, pairs, n_boot):
    """Amendment A4 (post hoc, after R10): bootstrap uncertainty of beta*, residual autocorrelation."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a4", "mode": mode, "version": 1}
    d = run_dir("a4", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    nb = 499 if mode == "full" else 10
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        tgt = A.TARGETS[p]
        vals = A.cluster_bootstrap(df, DL_TERMS, nb, 20261204,
                                   lambda st, bd, tgt=tgt: (sum(st["res"].params[t] for t in DL_TERMS),
                                                            RB.required_beta(st, bd, tgt)))
        arr = np.array([v for v in vals if v is not None and not np.isnan(np.sum(v))], dtype=float).reshape(-1, 2)
        out[f"bstar_boot.{p}"] = {"n": int(len(arr)), "bstar_lo": float(np.percentile(arr[:, 1], 2.5)),
                                  "bstar_hi": float(np.percentile(arr[:, 1], 97.5)),
                                  "p_reachable": float(np.mean(arr[:, 0] >= arr[:, 1]))}
        st = A.fe_fit(df, {}, DL_TERMS)
        res = st["res"]
        r = pd.Series(np.asarray(res.resid_pearson), index=df.index)
        dd = df.assign(r=r).sort_values(["country", "year"])
        dd["r_l1"] = dd.groupby("country")["r"].shift(1)
        dd = dd[dd.groupby("country")["year"].diff() == 1]
        rho = float(np.corrcoef(dd["r"], dd["r_l1"])[0, 1])
        rng = np.random.default_rng(20261204)
        cs = dd["country"].unique()
        g = {c: x for c, x in dd.groupby("country")}
        bs = []
        for _ in range(999):
            s = pd.concat([g[c] for c in rng.choice(cs, len(cs))])
            bs.append(np.corrcoef(s["r"], s["r_l1"])[0, 1])
        out[f"autocorr.{p}"] = {"rho1": rho, "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)), "n": int(len(dd))}
    save_run(d, cfg, out, None, [], t0)
    print("[a4] done", json.dumps(out, default=float), flush=True)


def exp_a5(mode, args, pairs, n_boot):
    """Amendment A5 (post hoc): population coverage, footnote-country exclusion, splice agreement, scenario support."""
    from amrtargets.data.load import ISO3_TO_ECDC
    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a5", "mode": mode, "version": 1}
    d = run_dir("a5", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    pop = pd.read_csv(os.path.join(DROOT, "data", "raw", "owid", "population.csv"))
    pop = pop[(pop["year"] == 2019) & pop["code"].isin(ISO3_TO_ECDC)]
    pop = pd.Series(pop["population_historical"].to_numpy(float), index=pop["code"].map(ISO3_TO_ECDC))
    allc = sorted(set(ears["country"]) - {"LI"})
    inc = sorted(panel[(panel["pair"] == "MRSA") & (panel["period"] == "dev")]["country"].unique())
    out["coverage"] = {"pop_share_included": float(pop.reindex(inc).sum() / pop.reindex(allc).sum())}
    excl = ["EL", "LU", "PT", "FI", "IT"]
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        r = RB.fit_spec(df[~df["country"].isin(excl)], DL_TERMS, "fe_w")
        out[f"excl_breaks.{p}"] = {k: r[k] for k in ("est", "lo", "hi", "G")}
    L = pd.read_csv(os.path.join(DROOT, "data", "derived", "esac_consumption_long.csv"))
    L = L[(L["indicator"] == "J01_total") & ~L["flag"].fillna("").str.contains("image")]
    w = L.pivot_table(index=["country_code", "year"], columns="source_report_year", values="value", aggfunc="first")
    diffs = []
    for a_, b_ in ((2019, 2021), (2021, 2025)):
        if a_ in w and b_ in w:
            diffs += list((w[b_] / w[a_] - 1).dropna().abs())
    out["splice"] = {"n": len(diffs), "median_abs_rel": float(np.median(diffs)), "max_abs_rel": float(np.max(diffs))}
    c = cons[(cons["year"] >= 2008) & (cons["year"] <= 2019) & cons["country"].isin(inc)].set_index(["country", "year"])["ddd"]
    falls = []
    for cc in inc:
        s = c.xs(cc) if cc in c.index.get_level_values(0) else pd.Series(dtype=float)
        if len(s) < 2:
            continue
        falls.append(float(s.min() / s.loc[s.index.min()] - 1) if s.index.min() in s.index else np.nan)
        falls[-1] = float(min(s.iloc[j:].min() / s.iloc[j] - 1 for j in range(len(s) - 1)))
    falls = np.array(falls)
    out["support"] = {"n_countries": int(len(falls)), "n_fall_20pct": int((falls <= -0.20).sum()),
                      "median_max_fall_pct": float(100 * np.median(falls))}
    save_run(d, cfg, out, None, [], t0)
    print("[a5] done", json.dumps(out, default=float), flush=True)


def exp_a6(mode, args, pairs, n_boot):
    """Amendment A6 (post hoc, after R11)."""
    from amrtargets.data.load import ISO3_TO_ECDC
    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a6", "mode": mode, "version": 1}
    d = run_dir("a6", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    mv = pd.read_csv(os.path.join(DROOT, "results", "multiverse_specs.csv")).dropna(subset=["est"])
    import glob as _g
    a2 = json.load(open(_g.glob(os.path.join(RUNS, "a2", "*", "seed_0", "metrics.json"))[0]))
    pop = pd.read_csv(os.path.join(DROOT, "data", "raw", "owid", "population.csv"))
    pop = pop[(pop["year"] == 2019) & pop["code"].isin(ISO3_TO_ECDC)]
    popw = pd.Series(pop["population_historical"].to_numpy(float), index=pop["code"].map(ISO3_TO_ECDC))
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = panel[(panel["pair"] == p) & (panel["period"] == "dev")]
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        m = mv[(mv["pair"] == p) & (mv["exposure"] == "J01_total")]
        by = {}
        for est, g in m.groupby("estimator"):
            by[est] = {"n": int(len(g)), "supported": int((g["lo"] >= b).sum()), "excluded": int((g["hi"] < b).sum()),
                       "includes": int(((g["lo"] < b) & (g["hi"] >= b)).sum()), "max_hi": float(g["hi"].max())}
        ld = a2[f"longdiff.{p}"]
        by["long_difference"] = {"n": len(ld), "supported": int(sum(v["lo"] >= b for v in ld.values())),
                                 "excluded": int(sum(v["hi"] < b for v in ld.values())),
                                 "includes": int(sum((v["lo"] < b) and (v["hi"] >= b) for v in ld.values())),
                                 "max_hi": float(max(v["hi"] for v in ld.values()))}
        out[f"by_estimator.{p}"] = by
        tot_sup = sum(v["supported"] for v in by.values())
        tot_exc = sum(v["excluded"] for v in by.values())
        tot_n = sum(v["n"] for v in by.values())
        out[f"summary.{p}"] = {"n": tot_n, "supported": tot_sup, "excluded": tot_exc, "includes": tot_n - tot_sup - tot_exc,
                               "max_total_est": float(m["est"].max()),
                               "change_at_max_total_pct": 100 * RB.eu_change_for_beta(st, df, max(float(m["est"].max()), 0.0))}
        base = df[df["year"] == 2019]
        out[f"weights.{p}"] = {"top_country": str(base.loc[base["R"].idxmax(), "country"]),
                               "top_share": float(base["R"].max() / base["R"].sum()),
                               "bstar_popweights": RB.required_beta(st, df, A.TARGETS[p], weights=popw)}
    save_run(d, cfg, out, None, [], t0)
    print("[a6] done", json.dumps(out, default=float), flush=True)


def exp_a7(mode, args, pairs, n_boot):
    """Amendment A7 (post hoc, after review cycle 2; committed before running; development data only)."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a7", "mode": mode, "version": 1}
    d = run_dir("a7", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]
    prim = ("MRSA", "3GCREC", "CRKP")
    L1 = ["x", "x_l1"]

    def verdict(r, b):
        return "supported" if r["lo"] >= b else ("excluded" if r["hi"] < b else "not determinable")

    def keep(r, b):
        return {**{k: r.get(k) for k in ("est", "se", "lo", "hi", "p", "G", "n")}, "verdict": verdict(r, b)}

    bstar = {}
    rows = []
    for p in prim:
        df = dev[dev["pair"] == p]
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        bstar[p] = b
        # A7.0 primary verdict with the protocol's bootstrap interval
        bs = A.cluster_bootstrap(df, DL_TERMS, n_boot, 20261201, A.beta_cum_from_state)
        bs = bs[~np.isnan(bs)]
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        out[f"primary_boot.{p}"] = {"beta_star": b, "beta_cum": float(sum(st["res"].params[t] for t in DL_TERMS)),
                                    "lo": lo, "hi": hi, "n_boot": int(len(bs)), "verdict": verdict({"lo": lo, "hi": hi}, b)}
        # A7.2 weighting x differencing
        for est in ("fe_w", "fe_uw", "fd", "fd_w", "ld3", "ld3_w", "ld5", "ld5_w"):
            for lags in (L1, DL_TERMS):
                if est.startswith("ld") and len(lags) > 2:
                    continue  # multi-year differences: lags 0-1 only (lag 2 inside a 3/5-year window is not separable)
                try:
                    r = RB.fit_spec(df, lags, est)
                except Exception as e:
                    r = {"est": np.nan, "lo": np.nan, "hi": np.nan, "error": str(e)[:80]}
                cls = ("levels" if est.startswith("fe") else "differences") + "_" + ("unweighted" if est in ("fe_uw", "fd", "ld3", "ld5") else "weighted")
                rows.append({"block": "A7.2", "pair": p, "estimator": est, "class": cls, "lags": len(lags) - 1,
                             **(keep(r, b) if not np.isnan(r["est"]) else {"est": np.nan})})
        # A7.3 window x weights
        for y0 in (2005, 2010, 2012):
            for est in ("fe_w", "fe_sqrtw", "fe_uw", "fe_tw"):
                r = RB.fit_spec(df[df["year"] >= y0], DL_TERMS, est)
                rows.append({"block": "A7.3", "pair": p, "estimator": est, "start": y0, "lags": 2, **keep(r, b)})
        # A7.4 effective clusters
        out[f"gstar.{p}"] = RB.effective_clusters(df, DL_TERMS)
        # A7.6 coverage
        out[f"cap1000.{p}"] = keep(RB.fit_spec(df, DL_TERMS, "fe_capw"), b)
        dd = df.sort_values(["country", "year"]).copy()
        ratio = dd.groupby("country")["N"].transform(lambda s: s / s.shift(1))
        step = ((ratio >= 2) | (ratio <= 0.5)).astype(int)
        dd["after"] = step.groupby(dd["country"]).cumsum() > 0
        out[f"drop_steps.{p}"] = {**keep(RB.fit_spec(dd[~dd["after"]], DL_TERMS, "fe_w"), b),
                                  "rows_dropped": int(dd["after"].sum()),
                                  "countries_affected": sorted(dd.loc[dd["after"], "country"].unique().tolist())}
    # A7.5 CRKP
    df = dev[dev["pair"] == "CRKP"]
    mx = df.groupby("country").apply(lambda g: (g["R"] / g["N"]).max())
    inf = sorted(mx[mx >= 0.02].index)
    for lab, sub in (("informative", df[df["country"].isin(inf)]), ("excl_EL", df[df["country"] != "EL"]),
                     ("excl_IT", df[df["country"] != "IT"]), ("excl_EL_IT", df[~df["country"].isin(["EL", "IT"])])):
        r = RB.fit_spec(sub, DL_TERMS, "fe_w")
        out[f"crkp.{lab}"] = {**keep(r, bstar["CRKP"]), "countries": sorted(sub["country"].unique().tolist())}
    out["crkp.n_informative"] = len(inf)
    # A7.7 composition: community exposure on primary rows, then add-one-in
    e2, c2 = load_data(mode, "J01_community")
    pc, _ = bp(e2, c2)
    pc = pc[pc["period"] == "dev"]
    for p in ("MRSA", "3GCREC"):
        prim_rows = dev[dev["pair"] == p]
        base = pc[pc["pair"] == p]
        keys = set(map(tuple, prim_rows[["country", "year"]].to_numpy()))
        m = base[[tuple(k) in keys for k in base[["country", "year"]].to_numpy()]]
        out[f"community_matched.{p}"] = keep(RB.fit_spec(m, DL_TERMS, "fe_w"), bstar[p])
        out[f"community_all.{p}"] = keep(RB.fit_spec(base, DL_TERMS, "fe_w"), bstar[p])
        extra = sorted(set(base["country"]) - set(prim_rows["country"]))
        add = {}
        for c in extra:
            sub = pd.concat([m, base[base["country"] == c]])
            add[c] = keep(RB.fit_spec(sub, DL_TERMS, "fe_w"), bstar[p])
        out[f"community_addone.{p}"] = add
    # descriptive included vs excluded (2019)
    inc = set(dev[dev["pair"] == "MRSA"]["country"])
    e19 = ears[(ears["year"] == 2019) & (ears["country"] != "LI") & ears["pair"].isin(prim)].copy()
    e19["pct"] = 100 * e19["R"] / e19["N"]
    c19 = c2[c2["year"] == 2019].set_index("country")["ddd"]
    desc = {}
    for grp, sel in (("included", e19["country"].isin(inc)), ("excluded", ~e19["country"].isin(inc))):
        g = e19[sel]
        cc = sorted(g["country"].unique())
        desc[grp] = {"n_countries": len(cc), "countries": cc,
                     **{f"median_pct_{p}": float(g[g["pair"] == p]["pct"].median()) for p in prim},
                     **{f"isolates_{p}": int(g[g["pair"] == p]["N"].sum()) for p in prim},
                     "median_community_ddd": float(c19.reindex(cc).median())}
    out["included_vs_excluded_2019"] = desc
    mv = pd.DataFrame(rows)
    tally = {}
    for p in prim:
        m = mv[(mv["block"] == "A7.2") & (mv["pair"] == p) & mv["est"].notna()]
        tally[p] = {c: {v: int((g["verdict"] == v).sum()) for v in ("supported", "excluded", "not determinable")}
                    for c, g in m.groupby("class")}
    out["tally_2x2"] = tally
    save_run(d, cfg, out, mv, [f"rows: {len(mv)}"], t0)
    print("[a7] done", json.dumps(out, default=float)[:3000], flush=True)


def exp_a8(mode, args, pairs, n_boot):
    """Amendment A8 (post hoc, after review cycle 2; committed before running; development data only)."""
    import statsmodels.api as sm
    from scipy import stats as sst

    from amrtargets.data.load import ISO3_TO_ECDC
    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a8", "mode": mode, "version": 1}
    d = run_dir("a8", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]
    prim = ("MRSA", "3GCREC", "CRKP")
    if mode == "full":
        pop = pd.read_csv(os.path.join(DROOT, "data", "raw", "owid", "population.csv"))
        pop = pop[pop["code"].isin(ISO3_TO_ECDC)].assign(country=lambda z: z["code"].map(ISO3_TO_ECDC))
        pop = pop.set_index(["country", "year"])["population_historical"]
    else:
        pop = None

    def glm_extra(df, extra):
        X = RB._fe_design(df, DL_TERMS + extra)
        res = sm.GLM((df["R"] / df["N"]).to_numpy(float), X, family=sm.families.Binomial(),
                     var_weights=df["N"].to_numpy(float)).fit(scale="X2", cov_type="cluster",
                                                             cov_kwds={"groups": pd.factorize(df["country"])[0]})
        return res

    nb = 499 if mode == "full" else 10
    for p in prim:
        df = dev[dev["pair"] == p].copy()
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        G = df["country"].nunique()
        lc = A.lincomb(st["res"], DL_TERMS)
        # A8.1 testing intensity
        if pop is not None:
            df["ltest"] = np.log(1e5 * df["N"] / [pop.get((c, y), np.nan) for c, y in zip(df["country"], df["year"])])
            dft = df.dropna(subset=["ltest"])
            r = glm_extra(dft, ["ltest"])
            li = A.lincomb(r, DL_TERMS)
            ti = RB.t_inference(li["est"], li["se"], dft["country"].nunique())
            out[f"testing.{p}"] = {**ti, "coef_ltest": float(r.params["ltest"]),
                                   "verdict": "supported" if ti["lo"] >= b else ("excluded" if ti["hi"] < b else "not determinable")}
        # A8.3 dynamic model
        dd = df.sort_values(["country", "year"]).copy()
        dd["yl"] = elogit(dd["R"], dd["N"])
        dd["ylag"] = dd.groupby("country")["yl"].shift(1)
        dd = dd[dd.groupby("country")["year"].diff() == 1].dropna(subset=["ylag"])

        def lr(bd):
            r_ = glm_extra(bd, ["ylag"])
            rho = float(r_.params["ylag"])
            return float(sum(r_.params[t] for t in DL_TERMS)) / (1 - rho), rho

        est_lr, rho = lr(dd)
        rng = np.random.default_rng(20261205)
        cs = dd["country"].unique()
        gg = {c: g for c, g in dd.groupby("country")}
        bs = []
        for _ in range(nb):
            pick = rng.choice(cs, len(cs))
            bd = pd.concat([gg[c].assign(country=f"{c}#{i}") for i, c in enumerate(pick)], ignore_index=True)
            try:
                bs.append(lr(bd)[0])
            except Exception:
                pass
        bs = np.array(bs, float)
        bs = bs[np.isfinite(bs)]
        out[f"dynamic.{p}"] = {"rho": rho, "beta_lr": est_lr, "lo": float(np.percentile(bs, 2.5)),
                               "hi": float(np.percentile(bs, 97.5)), "n_boot": int(len(bs))}
        # A8.2 reverse causation
        if p in ("MRSA", "3GCREC"):
            rc = df.sort_values(["country", "year"]).copy()
            g = rc.groupby("country")
            rc["dx"] = g["x"].diff()
            rc["yl"] = elogit(rc["R"], rc["N"])
            rc["ylag"] = rc.groupby("country")["yl"].shift(1)
            rc = rc[g["year"].diff() == 1].dropna(subset=["dx", "ylag"])
            r = RB.fit_linear_twfe(rc, "dx", ["ylag"])
            out[f"reverse.{p}"] = {k: r[k] for k in ("est", "lo", "hi", "p", "G", "n")}
        # A8.4 beta* variants
        bv = {"primary": b}
        for y0 in (2005, 2010):
            cc = set(df[df["year"] == y0]["country"]) & set(df[df["year"] == 2019]["country"])
            sub = df[df["country"].isin(cc)]
            if len(cc) >= 5:
                s2 = A.fe_fit(sub, {}, DL_TERMS)
                bv[f"longdiff_sample_{y0}"] = RB.required_beta(s2, sub, A.TARGETS[p])
                bv[f"longdiff_sample_{y0}_n"] = len(cc)
        coefs = np.array([st["res"].params[t] for t in DL_TERMS])
        shares = coefs / coefs.sum()
        bv["lag_profile_shares"] = shares.tolist()
        bv["lag_profile"] = RB.required_beta(st, df, A.TARGETS[p], lag_shares=shares)
        r3 = df[df["year"].between(2017, 2019)].groupby("country")["R"].mean()
        bv["weights_2017_2019"] = RB.required_beta(st, df, A.TARGETS[p], weights=r3)
        out[f"bstar_variants.{p}"] = bv
        # A8.5 precision
        q = sst.t.ppf(0.975, G - 1) + sst.t.ppf(0.80, G - 1)
        out[f"mde.{p}"] = {"se": lc["se"], "mde": float(q * lc["se"]), "G": int(G),
                           "excluded_if_est_below": float(b - sst.t.ppf(0.975, G - 1) * lc["se"]),
                           "supported_if_est_above": float(b + sst.t.ppf(0.975, G - 1) * lc["se"])}
    # A8.5 MDE by estimator class from the multiverse
    mv = pd.read_csv(os.path.join(DROOT, "results", "multiverse_specs.csv")).dropna(subset=["est"])
    mv = mv[mv["exposure"] == "J01_total"]
    out["mde_by_estimator"] = {f"{p}.{e}": float(np.median(g["se"]) * (sst.t.ppf(0.975, 19) + sst.t.ppf(0.80, 19)))
                               for (p, e), g in mv.groupby(["pair", "estimator"])}
    # A8.6 specification-curve permutation test (total J01 specifications in the multiverse grid)
    specs = [(est, lags) for est in ("fe_w", "fe_uw", "fe_trend", "fd") for lags in (["x", "x_l1"], DL_TERMS)]
    nperm = 199 if mode == "full" else 5
    for p in prim:
        df = dev[dev["pair"] == p]
        obs = float(np.median([RB.fit_spec(df, l_, e_)["est"] for e_, l_ in specs]))
        rng = np.random.default_rng(20261206)
        cs = sorted(df["country"].unique())
        xcols = ["x", "x_l1", "x_l2"]
        xs = {c: df[df["country"] == c].set_index("year")[xcols] for c in cs}
        null = []
        for _ in range(nperm):
            perm = dict(zip(cs, rng.permutation(cs)))
            parts = []
            for c in cs:
                g = df[df["country"] == c].drop(columns=xcols).set_index("year")
                g = g.join(xs[perm[c]], how="inner").reset_index()
                parts.append(g)
            pd_ = pd.concat(parts, ignore_index=True)
            try:
                null.append(float(np.median([RB.fit_spec(pd_, l_, e_)["est"] for e_, l_ in specs])))
            except Exception:
                pass
        null = np.array(null)
        out[f"speccurve_perm.{p}"] = {"median_obs": obs, "n_perm": int(len(null)),
                                      "p_two_sided": float((np.sum(np.abs(null) >= abs(obs)) + 1) / (len(null) + 1))}
    save_run(d, cfg, out, None, [], t0)
    print("[a8] done", json.dumps(out, default=float)[:3000], flush=True)


def exp_a9(mode, args, pairs, n_boot):
    """Amendment A9 (post hoc, after R15): corrected reconciliation start point (log-log TWFE, EU-27, 2013-2023)."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a9", "mode": mode, "version": 1}
    d = run_dir("a9", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a9] REFUSED: uses 2020-2023 outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    log_test_access("a9_reconciliation", "Amendment A9.1 corrected reconciliation (log-log TWFE, EU-27, 2013-2023)", mode)
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    e = ears[ears["pair"] == "MRSA"].merge(cons, on=["country", "year"])
    e = e[(e["N"] >= 30) & (e["R"] > 0) & ~e["country"].isin(["LI", "NO", "IS", "UK"])].copy()
    e["ln_pct"] = np.log(100 * e["R"] / e["N"])
    e["x"] = np.log(e["ddd"])
    steps = []
    s0 = e[(e["year"] >= 2013) & (e["year"] <= 2023)]
    steps.append(("S0* their model: ln %R ~ ln DDD, TWFE, OLS, EU countries, 2013-2023", RB.fit_linear_twfe(s0, "ln_pct", ["x"])))
    n = s0.groupby("country")["year"].nunique()
    s0b = s0[s0["country"].isin(n[n == 11].index)]
    steps.append(("S0*b balanced countries (all 11 years)", RB.fit_linear_twfe(s0b, "ln_pct", ["x"])))
    s1 = e[(e["year"] >= 2005) & (e["year"] <= 2019)]
    steps.append(("S1 + years 2005-2019", RB.fit_linear_twfe(s1, "ln_pct", ["x"])))
    s2 = panel[(panel["pair"] == "MRSA") & (panel["period"] == "dev") & (panel["R"] > 0)].copy()
    s2["ln_pct"] = np.log(100 * s2["R"] / s2["N"])
    s2["y_logit"] = elogit(s2["R"], s2["N"])
    steps.append(("S2 + primary sample (20 countries)", RB.fit_linear_twfe(s2, "ln_pct", ["x"])))
    steps.append(("S3 + logit outcome", RB.fit_linear_twfe(s2, "y_logit", ["x"])))
    steps.append(("S4 + lags 0-2", RB.fit_linear_twfe(s2, "y_logit", DL_TERMS)))
    steps.append(("S5 + binomial weights (primary model)", RB.fit_spec(s2, DL_TERMS, "fe_w")))
    out = {"reconcile": {k: {"est": v["est"], "lo": v["lo"], "hi": v["hi"], "p": v["p"], "G": v["G"], "n": v["n"]} for k, v in steps}}
    save_run(d, cfg, out, None, [], t0)
    print("[a9] done", json.dumps(out, default=float), flush=True)


def exp_a10(mode, args, pairs, n_boot):
    """Amendment A10 (post hoc, after R19; committed before running; development data only)."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a10", "mode": mode, "version": 1}
    d = run_dir("a10", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]
    nperm = 999 if mode == "full" else 5
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p]
        st = A.fe_fit(df, {}, DL_TERMS)
        tgt = A.TARGETS[p]
        bs = {"primary": RB.required_beta(st, df, tgt)}
        for dlt, lab in ((-0.01, "m1"), (-0.02, "m2"), (-0.05, "m5"), (0.02, "p2")):
            req = (1 + tgt) / (1 + dlt) - 1
            bs[f"delta_{lab}"] = RB.required_beta(st, df, req) if req < 0 else 0.0
            bs[f"delta_{lab}_required_prop_change"] = req
        out[f"bstar_incidence.{p}"] = bs
        out[f"speccurve_perm999.{p}"] = RB.speccurve_permutation(df, nperm, 20261207)
    save_run(d, cfg, out, None, [], t0)
    print("[a10] done", json.dumps(out, default=float), flush=True)


def exp_a11(mode, args, pairs, n_boot):
    """Amendment A11 (post hoc, after R20; committed before running; development data only)."""
    from scipy import stats as sst

    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a11", "mode": mode, "version": 1}
    d = run_dir("a11", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]

    def verdict(lo, hi, b):
        return "supported" if lo >= b else ("excluded" if hi < b else "not determinable")

    big = "IT" if mode == "full" else None
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p]
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        G = df["country"].nunique()
        # A11.1 country-trend model
        r = RB.fit_spec(df, DL_TERMS, "fe_trend")
        q = sst.t.ppf(0.975, G - 1) + sst.t.ppf(0.80, G - 1)
        out[f"trend.{p}"] = {**{k: r[k] for k in ("est", "se", "lo", "hi", "G")}, "beta_star": b,
                             "mde": float(q * r["se"]), "verdict": verdict(r["lo"], r["hi"], b)}
        # A11.2 excluding the largest-weight country; matched weights
        if big is None:
            big = df[df["year"] == df["year"].max()].sort_values("R").iloc[-1]["country"]
        sub = df[df["country"] != big]
        s2 = A.fe_fit(sub, {}, DL_TERMS)
        b2 = RB.required_beta(s2, sub, A.TARGETS[p])
        r2 = RB.fit_spec(sub, DL_TERMS, "fe_w")
        out[f"excl_{'IT' if mode == 'full' else 'top'}.{p}"] = {**{k: r2[k] for k in ("est", "lo", "hi", "G")}, "beta_star": b2,
                                                               "verdict": verdict(r2["lo"], r2["hi"], b2)}
        w_est = df.groupby("country")["N"].sum()
        out[f"bstar_estweights.{p}"] = {"beta_star": RB.required_beta(st, df, A.TARGETS[p], weights=w_est),
                                        "top_country": str(w_est.idxmax()), "top_share": float(w_est.max() / w_est.sum())}
        # A11.3 t(G*-1)
        gs = RB.effective_clusters(df, DL_TERMS)["G_star"]
        lc = A.lincomb(st["res"], DL_TERMS)
        dfree = max(gs - 1, 1)
        qq = sst.t.ppf(0.975, dfree)
        lo, hi = lc["est"] - qq * lc["se"], lc["est"] + qq * lc["se"]
        out[f"tgstar.{p}"] = {"est": lc["est"], "lo": float(lo), "hi": float(hi), "df": float(dfree), "verdict": verdict(lo, hi, b)}
    save_run(d, cfg, out, None, [], t0)
    print("[a11] done", json.dumps(out, default=float), flush=True)


def exp_a12(mode, args, pairs, n_boot):
    """Amendment A12 (post hoc): per-year MAE and paired differences vs persistence from released predictions."""
    import glob as _g
    cfg = {"exp": "a12", "mode": mode, "version": 1}
    d = run_dir("a12", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a12] REFUSED: reads 2020-2024 outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    log_test_access("a12_peryear", "Amendment A12 per-year MAE and paired differences vs persistence (released predictions)", mode)
    out, rows = {}, []
    for p in ("MRSA", "3GCREC", "CRKP"):
        preds = {}
        for mod in ("M0", "M1", "M2", "M3", "M4", "M5", "M6"):
            c = {"exp": "release_test", "mode": mode, "pair": p, "model": mod}
            base = os.path.dirname(run_dir("release_test", c, 0))
            fs = sorted(_g.glob(os.path.join(base, "seed_*", "predictions.csv")))
            if not fs:
                continue
            dd = pd.concat([pd.read_csv(f) for f in fs]).groupby(["country", "year"], as_index=False)["abs_err_pp"].mean()
            preds[mod] = dd
        if "M0" not in preds:
            continue
        for mod, dd in preds.items():
            for y, g in dd.groupby("year"):
                rows.append({"pair": p, "model": mod, "year": int(y), "mae_pp": float(g["abs_err_pp"].mean()), "n": int(len(g))})
            if mod == "M0":
                continue
            for lab, yrs in (("all", range(2020, 2025)), ("2022_2024", range(2022, 2025))):
                j = dd.merge(preds["M0"], on=["country", "year"], suffixes=("_m", "_0"))
                j = j[j["year"].isin(yrs)]
                j["diff"] = j["abs_err_pp_m"] - j["abs_err_pp_0"]
                rng = np.random.default_rng(20261208)
                cs = j["country"].unique()
                gg = {c_: x["diff"].to_numpy() for c_, x in j.groupby("country")}
                nb = 1999 if mode == "full" else 50
                bs = [np.mean(np.concatenate([gg[c_] for c_ in rng.choice(cs, len(cs))])) for _ in range(nb)]
                out[f"vs_M0.{p}.{mod}.{lab}"] = {"diff_pp": float(j["diff"].mean()), "lo": float(np.percentile(bs, 2.5)),
                                                 "hi": float(np.percentile(bs, 97.5)), "n": int(len(j))}
    save_run(d, cfg, out, pd.DataFrame(rows), [], t0)
    print("[a12] done", json.dumps(out, default=float)[:2500], flush=True)


def exp_a13(mode, args, pairs, n_boot):
    """Amendment A13 (post hoc, after R24/R25; committed before running; development data only)."""
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a13", "mode": mode, "version": 1}
    d = run_dir("a13", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    t0 = time.time()
    out, rows = {}, []
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]
    nb = 499 if mode == "full" else 5
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p].dropna(subset=DL_TERMS)
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        tau2 = RB.tau2_logit(df, DL_TERMS)
        out[f"tau2.{p}"] = {"tau2": tau2}
        groups = {c: g for c, g in df.groupby("country")}
        cs = list(groups)
        for model, trends in (("levels", False), ("trend", True)):
            for scheme in ("N", "sqrtN", "none", "vc"):
                r = RB.fit_weighted(df, DL_TERMS, RB.weight_vector(df, scheme, tau2), trends=trends)
                rng = np.random.default_rng(20261209)
                bs = []
                for _ in range(nb):
                    pick = rng.choice(cs, len(cs))
                    bd = pd.concat([groups[c].assign(country=f"{c}#{i}") for i, c in enumerate(pick)], ignore_index=True)
                    try:
                        bs.append(RB.fit_weighted(bd, DL_TERMS, RB.weight_vector(bd, scheme, tau2), trends=trends, cluster=False)["est"])
                    except Exception:
                        pass
                bs = np.array(bs, float)
                bs = bs[np.isfinite(bs)]
                blo, bhi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
                v = "supported" if blo >= b else ("excluded" if bhi < b else "not determinable")
                vt = "supported" if r["lo"] >= b else ("excluded" if r["hi"] < b else "not determinable")
                rows.append({"pair": p, "model": model, "weights": scheme, "est": r["est"], "lo_t": r["lo"], "hi_t": r["hi"],
                             "boot_lo": blo, "boot_hi": bhi, "n_boot": int(len(bs)), "beta_star": b,
                             "verdict_boot": v, "verdict_t": vt})
        sub = [x for x in rows if x["pair"] == p]
        out[f"summary.{p}"] = {"n": len(sub), "excluded_boot": sum(x["verdict_boot"] == "excluded" for x in sub),
                               "nd_boot": sum(x["verdict_boot"] == "not determinable" for x in sub),
                               "supported_boot": sum(x["verdict_boot"] == "supported" for x in sub),
                               "weighting_independent": all(x["verdict_boot"] == "excluded" for x in sub)}
    save_run(d, cfg, out, pd.DataFrame(rows), [], t0)
    print("[a13] done", json.dumps(out, default=float), flush=True)


def exp_a14(mode, args, pairs, n_boot):
    """Amendment A14 (post hoc, after R24/R25; committed before running). A14.6 reads 2019-2022 outcomes (logged)."""
    import statsmodels.api as sm

    from amrtargets.data.load import ROOT as DROOT
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a14", "mode": mode, "version": 1}
    d = run_dir("a14", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a14] REFUSED: A14.6 reads 2019-2022 outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    out = {}
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]

    def verdict(r, b):
        return "supported" if r["lo"] >= b else ("excluded" if r["hi"] < b else "not determinable")

    # A14.1 identifying variation
    cy = dev[dev["pair"] == "MRSA"].drop_duplicates(["country", "year"])
    X = RB._fe_design(cy.assign(z=0.0), ["z"]).drop(columns=["z"])
    res = sm.OLS(cy["x"].to_numpy(float), X).fit()
    resid = np.asarray(res.resid, float)
    out["variation"] = {"sd_resid_x": float(resid.std(ddof=1)), "cut": float(abs(np.log(0.8))),
                        "share_abs_resid_gt_cut": float(np.mean(np.abs(resid) > abs(np.log(0.8)))), "n": int(len(resid))}
    # A14.4 reliability
    if mode == "full":
        L = pd.read_csv(os.path.join(DROOT, "data", "derived", "esac_consumption_long.csv"))
        L = L[(L["indicator"] == "J01_total") & ~L["flag"].fillna("").str.contains("image")]
        w = L.pivot_table(index=["country_code", "year"], columns="source_report_year", values="value", aggfunc="first")
        diffs = []
        for a_, b_ in ((2019, 2021), (2021, 2025)):
            if a_ in w and b_ in w:
                diffs += list(np.log(w[b_] / w[a_]).dropna())
        su2 = float(np.var(diffs, ddof=1) / 2)
    else:
        su2 = 0.0
    sx2 = float(resid.var(ddof=1))
    lam = 1 - su2 / sx2
    out["reliability"] = {"sigma2_u": su2, "sigma2_x_resid": sx2, "lambda": lam}
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p]
        st = A.fe_fit(df, {}, DL_TERMS)
        b = RB.required_beta(st, df, A.TARGETS[p])
        r0 = RB.fit_spec(df, DL_TERMS, "fe_w")
        out[f"reliability_corrected.{p}"] = {"est": r0["est"] / lam, "lo": r0["lo"] / lam, "hi": r0["hi"] / lam,
                                             "verdict": verdict({"lo": r0["lo"] / lam, "hi": r0["hi"] / lam}, b)}
        # A14.2 balanced
        yrs = range(2008, 2020)
        n = df[df["year"].isin(yrs)].groupby("country")["year"].nunique()
        bal = df[df["country"].isin(n[n == len(yrs)].index) & df["year"].isin(yrs)]
        if bal["country"].nunique() >= 5:
            sb = A.fe_fit(bal, {}, DL_TERMS)
            bb = RB.required_beta(sb, bal, A.TARGETS[p])
            rb = RB.fit_spec(bal, DL_TERMS, "fe_w")
            out[f"balanced.{p}"] = {**{k: rb[k] for k in ("est", "lo", "hi", "G")}, "beta_star": bb, "verdict": verdict(rb, bb)}
        # A14.3 splice indicators
        dd = df.copy()
        extra = []
        for c in sorted(dd["country"].unique())[1:]:
            for yy in (2012, 2019):
                nm = f"sp_{c}_{yy}"
                dd[nm] = ((dd["country"] == c) & (dd["year"] >= yy)).astype(float)
                if dd[nm].std() > 0:
                    extra.append(nm)
        Xs = RB._fe_design(dd, DL_TERMS + extra)
        Xs = Xs.loc[:, Xs.std() > 0].assign(const=1.0)
        import warnings as _w
        with _w.catch_warnings():
            _w.simplefilter("ignore")
            rs = sm.GLM((dd["R"] / dd["N"]).to_numpy(float), Xs, family=sm.families.Binomial(), var_weights=dd["N"].to_numpy(float)).fit(
                scale="X2", cov_type="cluster", cov_kwds={"groups": pd.factorize(dd["country"])[0]})
        a = np.array([1.0 if nm in DL_TERMS else 0.0 for nm in rs.params.index])
        ti = RB.t_inference(float(a @ rs.params.to_numpy()), float(np.sqrt(a @ rs.cov_params().to_numpy() @ a)), dd["country"].nunique())
        out[f"splice.{p}"] = {**{k: ti[k] for k in ("est", "lo", "hi")}, "verdict": verdict(ti, b)}
        # A14.5 coverage
        rc = RB.fit_spec(df[~df["country"].isin(["IT", "FR", "NL"])], DL_TERMS, "fe_w")
        out[f"excl_coverage.{p}"] = {**{k: rc[k] for k in ("est", "lo", "hi", "G")}, "verdict": verdict(rc, b)}
        out[f"beta_star.{p}"] = {"beta_star": b}
    # A14.6 pandemic natural experiment (logged)
    log_test_access("a14_pandemic", "Amendment A14.6 pandemic natural experiment (2019-2022 changes)", mode)
    inc = set(dev["country"])
    c_ = cons.set_index(["country", "year"])["ddd"]
    for p in ("MRSA", "3GCREC"):
        e = ears[(ears["pair"] == p) & ears["country"].isin(inc) & (ears["N"] >= 30)].set_index(["country", "year"])
        rows = []
        for cc in sorted(inc):
            if all(k in e.index for k in ((cc, 2019), (cc, 2022))) and all(k in c_.index for k in ((cc, 2019), (cc, 2021))):
                y0 = np.log((e.loc[(cc, 2019), "R"] + 0.5) / (e.loc[(cc, 2019), "N"] - e.loc[(cc, 2019), "R"] + 0.5))
                y1 = np.log((e.loc[(cc, 2022), "R"] + 0.5) / (e.loc[(cc, 2022), "N"] - e.loc[(cc, 2022), "R"] + 0.5))
                rows.append({"country": cc, "dy": y1 - y0, "dx": np.log(c_[(cc, 2021)] / c_[(cc, 2019)]),
                             "w": e.loc[(cc, 2019), "N"] + e.loc[(cc, 2022), "N"]})
        j = pd.DataFrame(rows)
        if len(j) >= 5:
            rr = sm.WLS(j["dy"], sm.add_constant(j["dx"]), weights=j["w"]).fit(cov_type="HC3")
            est, se = float(rr.params.iloc[1]), float(rr.bse.iloc[1])
            from scipy import stats as sst
            q = sst.t.ppf(0.975, len(j) - 2)
            b = out[f"beta_star.{p}"]["beta_star"]
            r_ = {"est": est, "lo": est - q * se, "hi": est + q * se}
            out[f"pandemic.{p}"] = {**r_, "n": int(len(j)), "mean_dx": float(j["dx"].mean()), "verdict": verdict(r_, b)}
    save_run(d, cfg, out, None, [], t0)
    print("[a14] done", json.dumps(out, default=float), flush=True)


def exp_a15(mode, args, pairs, n_boot):
    """Amendment A15 (post hoc, after R26-R29; committed before running). A15.1 reads held-out outcomes (logged)."""
    import statsmodels.api as sm
    from scipy import stats as sst

    from amrtargets.models.models import expit
    from amrtargets.preprocessing.panel import build_panel as bp
    from amrtargets.statistics import robustness as RB
    cfg = {"exp": "a15", "mode": mode, "version": 1}
    d = run_dir("a15", cfg, 0)
    if os.path.exists(os.path.join(d, "DONE")) and args.resume:
        return
    if not args.release or not args.reason:
        print("[a15] REFUSED: A15.1 reads held-out outcomes; needs --release and --reason", flush=True)
        return
    t0 = time.time()
    out, rows = {}, []
    ears, cons = load_data(mode)
    panel, _ = bp(ears, cons)
    dev = panel[panel["period"] == "dev"]
    inc = sorted(set(dev["country"]))
    c_ = cons.set_index(["country", "year"])["ddd"]

    def change_reg(p, xc0, xc1, yr0, yr1, weighted):
        e = ears[(ears["pair"] == p) & ears["country"].isin(inc) & (ears["N"] >= 30)].set_index(["country", "year"])
        rr = []
        for cc in inc:
            ks = ((cc, yr0), (cc, yr1))
            if all(k in e.index for k in ks) and all((cc, y) in c_.index for y in (xc0, xc1)):
                lg = [np.log((e.loc[k, "R"] + 0.5) / (e.loc[k, "N"] - e.loc[k, "R"] + 0.5)) for k in ks]
                rr.append({"dy": lg[1] - lg[0], "dx": np.log(c_[(cc, xc1)] / c_[(cc, xc0)]), "w": e.loc[ks[0], "N"] + e.loc[ks[1], "N"]})
        j = pd.DataFrame(rr)
        if len(j) < 6:
            return None
        m = sm.WLS(j["dy"], sm.add_constant(j["dx"]), weights=j["w"] if weighted else 1.0).fit(cov_type="HC3")
        est, se = float(m.params.iloc[1]), float(m.bse.iloc[1])
        q = sst.t.ppf(0.975, len(j) - 2)
        return {"est": est, "lo": est - q * se, "hi": est + q * se, "n": int(len(j)), "mean_dx": float(j["dx"].mean())}

    bstar = {}
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p]
        bstar[p] = RB.required_beta(A.fe_fit(df, {}, DL_TERMS), df, A.TARGETS[p])
    # A15.2 placebo windows (development data)
    for p in ("MRSA", "3GCREC"):
        for w in (True, False):
            co = []
            for s in range(2006, 2017):
                r = change_reg(p, s, s + 2, s, s + 3, w)
                if r:
                    co.append(r["est"])
                    rows.append({"block": "A15.2", "pair": p, "weighted": w, "window": f"{s}-{s + 3}", **r})
            out[f"placebo.{p}.{'w' if w else 'uw'}"] = {"n_windows": len(co), "median": float(np.median(co)),
                                                       "min": float(np.min(co)), "max": float(np.max(co)), "coefs": co}
    # A15.3 simulation calibration (development data)
    nsim = 200 if mode == "full" else 3
    rng = np.random.default_rng(20261210)
    for p in ("MRSA", "3GCREC", "CRKP"):
        df = dev[dev["pair"] == p].dropna(subset=DL_TERMS).copy()
        st = A.fe_fit(df, {}, DL_TERMS)
        mu = np.clip(np.asarray(st["res"].fittedvalues, float), 1e-6, 1 - 1e-6)
        eta = np.log(mu / (1 - mu)) - sum(st["res"].params[t_] * df[t_].to_numpy(float) for t_ in DL_TERMS)
        tau2 = RB.tau2_logit(df, DL_TERMS)
        b = bstar[p]
        res = {f"{m}_{w}": {"below": 0, "includes": 0, "above": 0} for m in ("levels", "trend") for w in ("N", "none")}
        for _ in range(nsim):
            e2 = eta + (b / len(DL_TERMS)) * sum(df[t_].to_numpy(float) for t_ in DL_TERMS) + rng.normal(0, np.sqrt(tau2), len(df))
            sim = df.assign(R=rng.binomial(df["N"].astype(int).to_numpy(), expit(e2)).astype(float))
            for m, tr in (("levels", False), ("trend", True)):
                for w in ("N", "none"):
                    try:
                        r = RB.fit_weighted(sim, DL_TERMS, RB.weight_vector(sim, w), trends=tr)
                    except Exception:
                        continue
                    k = "below" if r["hi"] < b else ("above" if r["lo"] >= b else "includes")
                    res[f"{m}_{w}"][k] += 1
        out[f"calibration.{p}"] = {"beta_star": b, "tau2": tau2, "nsim": nsim,
                                   **{k: {kk: vv / nsim for kk, vv in v.items()} for k, v in res.items()}}
    # A15.4 Spain (development data)
    e2_, c2_ = load_data(mode, "J01_community")
    pc, _ = bp(e2_, c2_)
    pc = pc[(pc["period"] == "dev") & (pc["pair"] == "MRSA")]
    for lab, sub in (("excl_ES", pc[pc["country"] != "ES"]), ("excl_ES_2016on", pc[~((pc["country"] == "ES") & (pc["year"] >= 2016))])):
        r = RB.fit_spec(sub, DL_TERMS, "fe_w")
        out[f"spain.{lab}"] = {**{k: r[k] for k in ("est", "lo", "hi", "G")},
                               "verdict": "supported" if r["lo"] >= bstar["MRSA"] else ("excluded" if r["hi"] < bstar["MRSA"] else "not determinable")}
    # A15.1 pandemic variants (held-out outcomes; logged)
    log_test_access("a15_pandemic_variants", "Amendment A15.1 pandemic comparison windows and weightings", mode)
    for p in ("MRSA", "3GCREC"):
        for (x0, x1, y0, y1) in ((2019, 2020, 2019, 2021), (2019, 2021, 2019, 2022), (2019, 2021, 2019, 2023), (2019, 2022, 2019, 2024)):
            for w in (True, False):
                r = change_reg(p, x0, x1, y0, y1, w)
                if r:
                    lab = f"{x0}_{x1}_{y1}_{'w' if w else 'uw'}"
                    out[f"pandemic.{p}.{lab}"] = r
                    rows.append({"block": "A15.1", "pair": p, "weighted": w, "window": lab, **r})
        for w in ("w", "uw"):
            pe = out.get(f"pandemic.{p}.2019_2021_2022_{w}")
            if pe:
                co = out[f"placebo.{p}.{w}"]["coefs"]
                out[f"placebo.{p}.{w}"]["share_ge_pandemic"] = float(np.mean(np.array(co) >= pe["est"]))
    save_run(d, cfg, out, pd.DataFrame(rows), [], t0)
    print("[a15] done", json.dumps({k: v for k, v in out.items() if not k.startswith("placebo")}, default=float)[:3000], flush=True)


EXPERIMENTS = {"assoc": exp_assoc, "scenario": exp_scenario, "sens": exp_sensitivity, "loo": exp_loo,
               "devcv": exp_devcv, "release_test": exp_release_test,
               "glass": exp_glass, "a1": exp_a1, "a2": exp_a2, "a2b": exp_a2b, "a3": exp_a3, "a4": exp_a4, "a5": exp_a5, "a6": exp_a6, "a7": exp_a7, "a8": exp_a8, "a9": exp_a9, "a10": exp_a10, "a11": exp_a11, "a12": exp_a12, "a13": exp_a13, "a14": exp_a14, "a15": exp_a15}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["quick", "full"], default="quick")
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--reason", default="")
    ap.add_argument("--no-resume", dest="resume", action="store_false")
    args = ap.parse_args()
    pairs = args.pairs or (PRIMARY + SECONDARY if args.mode == "full" else PRIMARY)
    pairs = [p for p in pairs if p in PAIRS]
    n_boot = 1999 if args.mode == "full" else 20
    for name, fn in EXPERIMENTS.items():
        if args.only and name not in args.only:
            continue
        fn(args.mode, args, pairs, n_boot)


if __name__ == "__main__":
    main()
