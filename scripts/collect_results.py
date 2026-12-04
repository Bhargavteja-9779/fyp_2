#!/usr/bin/env python3
"""Aggregate results/runs/** (mode=full) into results/metrics.json, results/statistics.json and
results/raw_results.csv. All manuscript numbers are read from metrics.json via placeholders."""
import glob
import json
import os

import numpy as np
import pandas as pd
import yaml
from statsmodels.stats.multitest import multipletests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "results")


def runs(exp):
    out = []
    for c in glob.glob(os.path.join(R, "runs", exp, "*", "seed_*", "config.yaml")):
        cfg = yaml.safe_load(open(c))
        d = os.path.dirname(c)
        if cfg.get("mode") != "full" or not os.path.exists(os.path.join(d, "DONE")):
            continue
        m = json.load(open(os.path.join(d, "metrics.json")))
        out.append((cfg, m, d))
    return out


def tci(d, G):
    """t(G-1) interval from a stored {est, se} dict (A3.4)."""
    from scipy import stats as _s
    q = _s.t.ppf(0.975, max(G - 1, 1))
    return d["est"] - q * d["se"], d["est"] + q * d["se"], float(2 * _s.t.sf(abs(d["est"] / d["se"]), max(G - 1, 1)))


def r(x, k=3):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), k)


def main():
    M, S, raw = {}, {}, []
    # Analysis A/B
    pv = {}
    for cfg, m, _ in runs("assoc"):
        p = cfg["pair"]
        s, a = m["symmetric"], m["asymmetric"]
        bc = s["beta_cum"]
        G = s["n_countries"]
        bc = {**bc, **dict(zip(("lo", "hi", "p"), tci(bc, G)))}
        for kk in ("beta_pos", "beta_neg", "pos_minus_neg"):
            a[kk] = {**a[kk], **dict(zip(("lo", "hi", "p"), tci(a[kk], G)))}
        M[f"assoc.{p}"] = {"beta_cum": r(bc["est"]), "lo": r(bc["lo"]), "hi": r(bc["hi"]), "p": r(bc["p"], 4),
                           "boot_lo": r(s["beta_cum_boot"]["lo"], 4), "boot_hi": r(s["beta_cum_boot"]["hi"], 4),
                           "or_10pct": r(np.exp(bc["est"] * np.log(1.1))), "n_countries": s["n_countries"],
                           "n_rows": s["n_rows"], "n_isolates": int(s["n_isolates"]),
                           "beta_pos": r(a["beta_pos"]["est"]), "beta_pos_lo": r(a["beta_pos"]["lo"]),
                           "beta_pos_hi": r(a["beta_pos"]["hi"]), "beta_neg": r(a["beta_neg"]["est"]),
                           "beta_neg_lo": r(a["beta_neg"]["lo"]), "beta_neg_hi": r(a["beta_neg"]["hi"]),
                           "asym_diff": r(a["pos_minus_neg"]["est"]), "asym_p": r(a["pos_minus_neg"]["p"], 4)}
        M[f"assoc.{p}"]["countries"] = ", ".join(m["countries"])
        raw.append({"analysis": "assoc", "pair": p, **M[f"assoc.{p}"]})
        pv[p] = (bc["p"], a["pos_minus_neg"]["p"])
        if p in ("MRSA", "3GCREC", "CRKP"):
            M["flow"] = m["flow"]
    prim = [p for p in ("MRSA", "3GCREC", "CRKP") if p in pv]
    if prim:
        for j, lab in ((0, "beta_cum"), (1, "asymmetry")):
            rej, padj, _, _ = multipletests([pv[p][j] for p in prim], method="holm")
            for p, pa, rj in zip(prim, padj, rej):
                S[f"holm.{lab}.{p}"] = {"p_raw": r(pv[p][j], 4), "p_holm": r(pa, 4), "reject_0.05": bool(rj)}
                M[f"assoc.{p}"][f"p_holm_{lab}"] = r(pa, 4)
    # Analysis E
    for cfg, m, _ in runs("scenario"):
        key = f"scenario.{cfg['pair']}.{cfg['model']}"
        rr = m["required_reduction_boot"]
        M[key] = {"eu_change_pct": r(100 * m["eu_change"], 2), "lo_pct": r(100 * m["eu_change_boot"]["lo"], 2),
                  "hi_pct": r(100 * m["eu_change_boot"]["hi"], 2), "target_pct": r(100 * m["target"], 1),
                  "p_meets_target": r(m["eu_change_boot"]["p_meets_target"], 3), "verdict": m["verdict"],
                  "required_reduction_pct": r(None if m["required_reduction"] is None else -100 * m["required_reduction"], 1),
                  "required_median_pct": r(None if rr["median"] is None else -100 * rr["median"], 1),
                  "required_lo_pct": r(None if rr["hi"] is None else -100 * rr["hi"], 1),
                  "required_hi_pct": r(None if rr["lo"] is None else -100 * rr["lo"], 1),
                  "share_unreachable": r(rr["share_nan_unreachable"], 3), "share_within_20": r(rr["share_within_20pct"], 3),
                  "n_countries": m["n_countries"], "eu_change_equal_w_pct": r(100 * m["eu_change_equal_w"], 2)}
        raw.append({"analysis": "scenario", "pair": cfg["pair"], "model": cfg["model"], **M[key]})
    # Analysis F
    for cfg, m, _ in runs("sens"):
        if "beta_cum" not in m:
            M[f"sens.{cfg['sens']}.{cfg['pair']}"] = {"status": m.get("status")}
            continue
        G = m["n_countries"]
        m["beta_cum"] = {**m["beta_cum"], **dict(zip(("lo", "hi", "p"), tci(m["beta_cum"], G)))}
        if "beta_leads" in m:
            m["beta_leads"] = {**m["beta_leads"], **dict(zip(("lo", "hi", "p"), tci(m["beta_leads"], G)))}
        e = {"beta_cum": r(m["beta_cum"]["est"]), "lo": r(m["beta_cum"]["lo"]), "hi": r(m["beta_cum"]["hi"]),
             "n_countries": m["n_countries"], "n_rows": m["n_rows"]}
        if "beta_leads" in m:
            e.update(lead=r(m["beta_leads"]["est"]), lead_lo=r(m["beta_leads"]["lo"]), lead_hi=r(m["beta_leads"]["hi"]),
                     lead_p=r(m["beta_leads"]["p"], 4))
        if "permutation" in m:
            e.update(perm_p=r(m["permutation"]["p_two_sided"], 4), perm_n=m["permutation"]["n"])
        M[f"sens.{cfg['sens']}.{cfg['pair']}"] = e
        raw.append({"analysis": "sens", "sens": cfg["sens"], "pair": cfg["pair"], **e})
    for cfg, m, _ in runs("loo"):
        M[f"loo.{cfg['pair']}"] = {"min": r(m["min"]), "max": r(m["max"])}
    # Analysis C (dev inner CV)
    for cfg, m, _ in runs("devcv"):
        k = f"devcv.{cfg['pair']}.{cfg['model']}"
        M.setdefault(k, {"inner_mae_pp": []})["inner_mae_pp"].append(m["inner_mae_pp"])
    for k, v in list(M.items()):
        if k.startswith("devcv."):
            vals = v["inner_mae_pp"]
            M[k] = {"inner_mae_pp": r(np.mean(vals), 3), "sd": r(np.std(vals), 3), "n_seeds": len(vals)}
    # Analysis C (locked test) and D
    rt = {}
    for cfg, m, d in runs("release_test"):
        rt.setdefault((cfg["pair"], cfg["model"]), []).append((m, d))
    for (p, mod), lst in rt.items():
        ms = [x[0] for x in lst]
        M[f"test.{p}.{mod}"] = {k: r(np.mean([x[k] for x in ms]), 3) for k in
                                ("mae_pp", "wmae_pp", "cover80", "cover95", "mean_log_score")}
        M[f"test.{p}.{mod}"]["mae_sd"] = r(np.std([x["mae_pp"] for x in ms]), 3)
        M[f"test.{p}.{mod}"]["n"] = ms[0]["n"]
    # paired comparison: best proposed (M5/M6) vs best consumption-free (M0-M3), cluster bootstrap by country
    for p in {k[0] for k in rt}:
        preds = {}
        for mod in ("M0", "M1", "M2", "M3", "M5", "M6"):
            if (p, mod) in rt:
                preds[mod] = pd.read_csv(os.path.join(rt[(p, mod)][0][1], "predictions.csv"))
        if not preds:
            continue
        base = min((m for m in ("M0", "M1", "M2", "M3") if m in preds), key=lambda m: preds[m]["abs_err_pp"].mean())
        prop = min((m for m in ("M5", "M6") if m in preds), key=lambda m: preds[m]["abs_err_pp"].mean())
        j = preds[prop][["country", "year", "abs_err_pp"]].merge(preds[base][["country", "year", "abs_err_pp"]],
                                                                 on=["country", "year"], suffixes=("_p", "_b"))
        j["diff"] = j["abs_err_pp_p"] - j["abs_err_pp_b"]
        rng = np.random.default_rng(20261201)
        cs = j["country"].unique()
        g = {c: x["diff"].to_numpy() for c, x in j.groupby("country")}
        bs = [np.mean(np.concatenate([g[c] for c in rng.choice(cs, len(cs))])) for _ in range(1999)]
        M[f"test_cmp_selected_on_test.{p}"] = {"proposed": prop, "baseline": base, "diff_pp": r(j["diff"].mean()),
                              "lo": r(np.percentile(bs, 2.5)), "hi": r(np.percentile(bs, 97.5))}
    for cfg, m, _ in runs("glass"):
        a = m["assoc"]
        a["beta_cum"] = {**a["beta_cum"], **dict(zip(("lo", "hi", "p"), tci(a["beta_cum"], m["n_countries"])))}
        M[f"glass.{cfg['pair']}"] = {"beta_cum": r(a["beta_cum"]["est"]), "lo": r(a["beta_cum"]["lo"]),
                                     "hi": r(a["beta_cum"]["hi"]), "boot_lo": r(a["beta_cum_boot"]["lo"]),
                                     "boot_hi": r(a["beta_cum_boot"]["hi"]), "n_countries": m["n_countries"],
                                     "n_rows": m["n_rows"], **{f"hold_{k}": r(v["mae_pp"]) for k, v in m["holdout"].items()}}
    # Amendment A1 (post hoc)
    for cfg, m, d in runs("a1"):
        for k, v in m.items():
            if k.startswith(("required.", "multiverse.")):
                M[f"a1.{k}"] = {kk: (r(vv, 4) if isinstance(vv, float) else (vv.replace("contradicted", "not supported") if isinstance(vv, str) else vv)) for kk, vv in v.items()}
        for i, (k, v) in enumerate(m["reconcile"].items()):
            M[f"a1.reconcile.S{i}"] = {"label": k, **{kk: r(vv, 3) for kk, vv in v.items() if kk in ("est", "lo", "hi", "p")},
                                       "G": v["G"], "n": v["n"]}
        for k, v in m["nested"].items():
            M[f"a1.nested.{k}"] = {kk: r(vv, 2) if isinstance(vv, float) else vv for kk, vv in v.items()}
        ex = m["extra"]
        M["a1.excluded_total_care"] = {"countries": ", ".join(ex["excluded_total_care_or_reimbursement"]),
                                       "n": len(ex["excluded_total_care_or_reimbursement"])}
        for k, v in ex.items():
            if isinstance(v, dict):
                M[f"a1.{k}"] = {kk: (r(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()}
        import shutil
        shutil.copy(os.path.join(d, "predictions.csv"), os.path.join(R, "multiverse_specs.csv"))
    for p in ("MRSA", "3GCREC"):
        if f"glass.{p}" in M and f"sens.lags01.{p}" in M:
            g, e = M[f"glass.{p}"], M[f"sens.lags01.{p}"]
            se_g, se_e = (g["hi"] - g["lo"]) / (2 * 1.96), (e["hi"] - e["lo"]) / (2 * 1.96)
            dlt = g["beta_cum"] - e["beta_cum"]
            se = float(np.sqrt(se_g ** 2 + se_e ** 2))
            M[f"glass_minus_eu.{p}"] = {"diff": r(dlt), "lo": r(dlt - 1.96 * se), "hi": r(dlt + 1.96 * se)}
    for exp_name in ("a2", "a2b", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10", "a11", "a12", "a13", "a14", "a15"):
        for cfg, m, d in runs(exp_name):
            for k, v in m.items():
                if isinstance(v, dict) and k not in ("longdiff",):
                    if k.startswith("longdiff."):
                        for kk, vv in v.items():
                            M[f"{exp_name}.{k}.{kk}"] = {a: (r(b, 3) if isinstance(b, float) else b) for a, b in vv.items()}
                    else:
                        M[f"{exp_name}.{k}"] = {a: (r(b, 4) if isinstance(b, float) else b) for a, b in v.items()}
    # A9: corrected reconciliation steps, flattened with labels; A7 specification rows
    if "a9.reconcile" in M:
        for i, (k, v) in enumerate(M.pop("a9.reconcile").items()):
            M[f"a9.reconcile.S{i}"] = {"label": k, **{kk: r(vv, 3) for kk, vv in v.items() if kk in ("est", "lo", "hi", "p")},
                                       "G": v["G"], "n": v["n"]}
    mvf = os.path.join(R, "multiverse_specs.csv")
    if os.path.exists(mvf):
        mv_ = pd.read_csv(mvf).dropna(subset=["est"])
        for p_, g in mv_[mv_["exposure"] == "J01_total"].groupby("pair"):
            M[f"mv_total_summary.{p_}"] = {"n": int(len(g)), "median": r(float(g["est"].median()), 4),
                                           "min": r(float(g["est"].min()), 4), "max": r(float(g["est"].max()), 4),
                                           "share_pos": r(float((g["est"] > 0).mean()), 4)}
    if "a7.tally_2x2" in M:
        for p_, cl in M["a7.tally_2x2"].items():
            for c_, v in cl.items():
                v["nd"] = v["not determinable"]
    for cfg, m, d in runs("a13"):
        import shutil
        shutil.copy(os.path.join(d, "predictions.csv"), os.path.join(R, "a13_specs.csv"))
        for _, rr in pd.read_csv(os.path.join(d, "predictions.csv")).iterrows():
            M[f"a13.{rr['model']}_{rr['weights']}.{rr['pair']}"] = {k: (r(rr[k], 4) if isinstance(rr[k], float) else rr[k])
                                                                     for k in ("est", "boot_lo", "boot_hi", "lo_t", "hi_t", "verdict_boot")}
    for cfg, m, d in runs("a12"):
        import shutil
        shutil.copy(os.path.join(d, "predictions.csv"), os.path.join(R, "a12_mae_by_year.csv"))
    for cfg, m, d in runs("a7"):
        import shutil
        shutil.copy(os.path.join(d, "predictions.csv"), os.path.join(R, "a7_specs.csv"))
    # t(G-1) inference for primary tests
    from scipy import stats as _st
    for p in ("MRSA", "3GCREC", "CRKP"):
        a = M.get(f"assoc.{p}")
        if a:
            a["p_t"], a["lo_t"], a["hi_t"] = a["p"], a["lo"], a["hi"]
    pt = [M[f"assoc.{p}"]["p_t"] for p in ("MRSA", "3GCREC", "CRKP") if f"assoc.{p}" in M]
    if len(pt) == 3:
        _, padj, _, _ = multipletests(pt, method="holm")
        for p, pa in zip(("MRSA", "3GCREC", "CRKP"), padj):
            M[f"assoc.{p}"]["p_holm_t"] = r(pa, 4)
    import sys as _sys
    _sys.path.insert(0, os.path.join(ROOT, "src"))
    from amrtargets.data.load import load_ears
    allc = sorted(set(load_ears()["country"]) - {"LI"})
    if "assoc.MRSA" in M:
        inc = M["assoc.MRSA"]["countries"].split(", ")
        exc = [c for c in allc if c not in inc]
        M["countries"] = {"n_all": len(allc), "excluded_primary": ", ".join(exc), "n_excluded_primary": len(exc)}
    acc = os.path.join(R, "test_access_log.csv")
    M["n_test_evaluations"] = int(len(pd.read_csv(acc))) if os.path.exists(acc) else 0
    json.dump(M, open(os.path.join(R, "metrics.json"), "w"), indent=1, sort_keys=True)
    json.dump(S, open(os.path.join(R, "statistics.json"), "w"), indent=1, sort_keys=True)
    pd.DataFrame(raw).to_csv(os.path.join(R, "raw_results.csv"), index=False)
    print(f"collected {len(M)} metric groups")


if __name__ == "__main__":
    main()
