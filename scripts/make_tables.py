#!/usr/bin/env python3
"""H.1: build manuscript tables ONLY from results/metrics.json -> tables/*.csv and tables/*.md."""
import json
import os

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "results", "metrics.json")))
OUT = os.path.join(ROOT, "tables")
os.makedirs(OUT, exist_ok=True)
LABEL = {"MRSA": "MRSA", "3GCREC": "E. coli, 3GC-R", "CRKP": "K. pneumoniae, carbapenem-R",
         "FQREC": "E. coli, FQ-R", "3GCRKP": "K. pneumoniae, 3GC-R", "CRPA": "P. aeruginosa, carbapenem-R",
         "CRACI": "Acinetobacter spp., carbapenem-R", "VREFM": "E. faecium, vancomycin-R"}
ORDER = list(LABEL)
CLASS = {"MRSA": ("class_J01C", "J01C"), "3GCREC": ("class_J01D", "J01D"), "CRKP": ("class_J01D", "J01D"),
         "3GCRKP": ("class_J01D", "J01D"), "FQREC": ("class_J01M", "J01M")}


def ci(e, lo, hi, k=2):
    return f"{e:.{k}f} ({lo:.{k}f} to {hi:.{k}f})"


def save(df, name, caption):
    df.to_csv(os.path.join(OUT, f"{name}.csv"), index=False)
    with open(os.path.join(OUT, f"{name}.md"), "w") as f:
        f.write(f"**{caption}**\n\n" + df.to_markdown(index=False) + "\n")


# Table 1 - analysed data
rows = []
for p in ORDER:
    a = M.get(f"assoc.{p}")
    if not a:
        continue
    t = M.get(f"test.{p}.M0", {})
    rows.append({"Pathogen–antimicrobial": LABEL[p], "Role": "primary" if p in ("MRSA", "3GCREC", "CRKP") else "secondary",
                 "Countries": a["n_countries"], "Country-years (development)": a["n_rows"],
                 "Isolates (development)": a["n_isolates"], "Country-years (locked test)": t.get("n", "")})
save(pd.DataFrame(rows), "table1_data", "Table 1. Country-years and invasive isolates analysed per pathogen–antimicrobial combination")

# Table 2 - associations
rows = []
for p in ORDER:
    a = M.get(f"assoc.{p}")
    if not a:
        continue
    cl = CLASS.get(p)
    c = M.get(f"sens.{cl[0]}.{p}") if cl else None
    g = M.get(f"glass.{p}")
    rows.append({"Pathogen–antimicrobial": LABEL[p],
                 "Total J01, β_cum (95% CI, cluster-robust)": ci(a["beta_cum"], a["lo"], a["hi"]),
                 "Bootstrap 95% CI": f"{a['boot_lo']:.2f} to {a['boot_hi']:.2f}",
                 "Holm-adjusted p": a.get("p_holm_beta_cum", "exploratory"),
                 "Increases, β+": ci(a["beta_pos"], a["beta_pos_lo"], a["beta_pos_hi"]),
                 "Decreases, β−": ci(a["beta_neg"], a["beta_neg_lo"], a["beta_neg_hi"]),
                 "Class-matched exposure, β_cum": (f"{cl[1]}: " + ci(c["beta_cum"], c["lo"], c["hi"])) if c and "beta_cum" in c else "",
                 "Non-EU GLASS, β_cum": ci(g["beta_cum"], g["lo"], g["hi"]) if g else ""})
save(pd.DataFrame(rows), "table2_associations",
     "Table 2. Within-country associations between log antibacterial consumption (lags 0–2, cumulative) and log-odds of resistance, development period")

# Table 3 - required coefficient vs evidence (Amendments A1-A3, post hoc) + pre-registered scenario
rows = []
for p in ("MRSA", "3GCREC", "CRKP"):
    q, s = M[f"a1.required.{p}"], M[f"scenario.{p}.symmetric"]
    bs, mvt, nyf, pl, mvv = M[f"a2.bstar_sens.{p}"], M[f"a3.mv_total.{p}"], M[f"a3.noyearfe.{p}"], M[f"a2.plain.{p}"], M[f"a2.mv_verdict.{p}"]
    cm = M[f"a2b.community.{p}"]
    rows.append({"Pathogen–antimicrobial": LABEL[p], "EU 2030 target (%)": s["target_pct"],
                 "β* (range over weighting/path/lag variants)": f"{q['beta_star']:.2f} ({bs['min_bstar']:.2f}–{max(bs['primary'], bs['lags04']):.2f})",
                 "Primary β_cum (95% CI)": ci(q["beta_cum"], q["lo_t"], q["hi_t"]), "Primary verdict": q["verdict"].replace("contradicted", "not supported"),
                 "Without year effects (95% CI); verdict": ci(nyf["beta_cum"], nyf["lo"], nyf["hi"]) + f"; {nyf['verdict']}",
                 "23-country community sample (95% CI); verdict": ci(cm["beta_cum"], cm["lo"], cm["hi"]) + f"; {cm['verdict']}",
                 "Total-J01 specifications not supported / supported (of n)": f"{mvt['n_not_supported']} / {mvt['n_supported']} (of {mvt['n']})",
                 "All specifications not supported / supported (of n)": f"{mvv['n_not_supported']} / {int(round(mvv['share_supported'] * mvv['n']))} (of {mvv['n']})",
                 "Best-case change with −20% consumption (%)": f"{pl['change_at_max_spec_pct']:.1f}",
                 "Pre-registered scenario change (%) and verdict": ci(s["eu_change_pct"], s["lo_pct"], s["hi_pct"], 1) + f"; {s['verdict']}"})
save_pd = pd.DataFrame(rows)
save(save_pd, "table3_targets",
     "Table 3. Coefficient required for the −20% consumption target to deliver each resistance target (β*), compared with the evidence")

# Table 4 - locked test
NAMES = {"M0": "Persistence", "M1": "Country linear trend", "M2": "Exponential smoothing", "M3": "Two-way FE, no consumption",
         "M4": "Gradient boosting", "M5": "FE + consumption lags (proposed)", "M6": "FE + asymmetric consumption (proposed)"}
rows = []
for p in ("MRSA", "3GCREC", "CRKP"):
    for m, nm in NAMES.items():
        t = M.get(f"test.{p}.{m}")
        if t:
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Model": nm, "MAE (pp)": t["mae_pp"], "Isolate-weighted MAE (pp)": t["wmae_pp"],
                         "80% interval coverage": t["cover80"], "95% interval coverage": t["cover95"], "Mean log score": t["mean_log_score"]})
for p in ("MRSA", "3GCREC", "CRKP"):
    n = M.get(f"a3.nested_shared.{p}")
    if n:
        for mod, k in (("M5", "5"), ("M6", "6")):
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Model": f"{NAMES[mod]} minus FE without consumption, shared extrapolation (15 settings; post hoc)",
                         "MAE (pp)": f"{n['d' + k + '_min']:+.2f} to {n['d' + k + '_max']:+.2f}; better in {n['n' + k + '_better']}/{n['n_cfg']}",
                         "Isolate-weighted MAE (pp)": "", "80% interval coverage": "", "95% interval coverage": "", "Mean log score": ""})
save(pd.DataFrame(rows), "table4_locked_test", "Table 4. Out-of-sample accuracy on the locked test period 2020–2024 (models fitted to 2019 and earlier)")

# Supplementary - reconciliation with Toprak Tuncer 2026
rows = []
for i in range(7):
    v = M.get(f"a1.reconcile.S{i}")
    if v:
        rows.append({"Step": v["label"], "Estimate (95% CI, t)": ci(v["est"], v["lo"], v["hi"], 3), "Countries": v["G"], "Country-years": v["n"]})
save(pd.DataFrame(rows), "tableS2_reconciliation",
     "Table S2. MRSA: from the specification of Toprak Tuncer et al. (2026) to the primary specification, one change at a time (post hoc)")

# Supplementary - sensitivity
rows = []
for k, v in sorted(M.items()):
    if k.startswith("sens.") and "beta_cum" in v:
        _, s, p = k.split(".")
        rows.append({"Analysis": s, "Pathogen–antimicrobial": LABEL.get(p, p), "β_cum (95% CI)": ci(v["beta_cum"], v["lo"], v["hi"]),
                     "Countries": v["n_countries"], "Country-years": v["n_rows"],
                     "Placebo leads (95% CI)": ci(v["lead"], v["lead_lo"], v["lead_hi"]) if "lead" in v else "",
                     "Permutation p": v.get("perm_p", "")})
save(pd.DataFrame(rows), "tableS1_sensitivity", "Table S1. Sensitivity and exploratory analyses (development period)")
print("tables written:", sorted(os.listdir(OUT)))
