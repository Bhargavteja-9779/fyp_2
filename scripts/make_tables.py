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


def save(df, name, caption, notes=""):
    df.to_csv(os.path.join(OUT, f"{name}.csv"), index=False)
    with open(os.path.join(OUT, f"{name}.md"), "w") as f:
        f.write(f"**{caption}**\n\n" + df.to_markdown(index=False) + "\n" + (f"\n{notes}\n" if notes else ""))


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
                 "Class-specific exposure (class): β_cum": (f"{cl[1]}: " + ci(c["beta_cum"], c["lo"], c["hi"])) if c and "beta_cum" in c else "",
                 "Non-EU GLASS, β_cum": ci(g["beta_cum"], g["lo"], g["hi"]) if g else ""})
save(pd.DataFrame(rows), "table2_associations",
     "Table 2. Within-country associations between log antibiotic consumption and log-odds of resistance, development period 2005–2019",
     "β_cum: cumulative coefficient over lags 0–2 (EU) or 0–1 (GLASS); 95% CIs cluster-robust with t(G−1); bootstrap: 1 999 country-cluster replicates. Holm-adjusted p for the three target combinations only. β+ and β−: responses to cumulative rises and falls (exploratory, weakly identified). Class-specific exposures use 26–27 countries, 2009–2022 (exploratory).")

# Table 3 - required coefficient vs evidence (post hoc Amendments A1-A4)
rows, rows_s3 = [], []
for p in ("MRSA", "3GCREC", "CRKP"):
    q, s = M[f"a1.required.{p}"], M[f"scenario.{p}.symmetric"]
    bb, mvt, nyf, pl, cm = (M[f"a4.bstar_boot.{p}"], M[f"a3.mv_total.{p}"], M[f"a3.noyearfe.{p}"],
                            M[f"a2.plain.{p}"], M[f"a2b.community.{p}"])
    sm = M[f"a6.summary.{p}"]
    rows.append({"Pathogen–antimicrobial": LABEL[p], "2030 target (%)": s["target_pct"],
                 "Required β* (95% CI)": ci(q["beta_star"], bb["bstar_lo"], bb["bstar_hi"]),
                 "Estimated β_cum (95% CI)": ci(q["beta_cum"], q["lo_t"], q["hi_t"]),
                 "P(β_cum ≥ β*)": f"{bb['p_reachable']:.2f}",
                 "Total-consumption specifications (n=20): CI excludes β* / includes β* / supports β*": f"{sm['excluded']} / {sm['includes']} / {sm['supported']}",
                 "Implied change at largest total-consumption estimate (%)": f"{sm['change_at_max_total_pct']:.1f}"})
    rows_s3.append({"Pathogen–antimicrobial": LABEL[p],
                    "Without year effects, β_cum (95% CI); verdict": ci(nyf["beta_cum"], nyf["lo"], nyf["hi"]) + f"; {nyf['verdict']}",
                    "23 countries, community consumption; verdict": ci(cm["beta_cum"], cm["lo"], cm["hi"]) + f"; {cm['verdict']}",
                    "Excluding total-care/reimbursement countries, β_cum (95% CI)": ci(M[f"a1.excl_totalcare.{p}"]["est"], M[f"a1.excl_totalcare.{p}"]["lo"], M[f"a1.excl_totalcare.{p}"]["hi"]),
                    "Refit 2005–2024 (uses test years), β_cum (95% CI)": ci(M[f"a1.scenario_extra.{p}"]["fullperiod_beta"], M[f"a1.scenario_extra.{p}"]["fullperiod_lo"], M[f"a1.scenario_extra.{p}"]["fullperiod_hi"]),
                    "Pre-registered scenario: implied change (%) (95% CI); verdict": ci(s["eu_change_pct"], s["lo_pct"], s["hi_pct"], 1) + f"; {s['verdict']}"})
save(pd.DataFrame(rows), "table3_targets",
     "Table 3. Coefficient required for a 20% cut in total consumption to meet each 2030 target, compared with the estimated coefficient (20 countries, 2005–2019)",
     "Total-consumption specifications: four estimators × two lag structures × two samples (16) and four long-difference estimators. β*: value of β_cum at which a linear 20% fall in total consumption from 2019 to 2030 gives the target change in resistant BSI incidence (each country's fitted 2019 level held fixed; total BSI incidence assumed unaffected); 95% CI and P(β_cum ≥ β*) from 499 country-bootstrap replicates refitting both quantities. Estimated β_cum: primary model, cluster-robust t(19) CI. Verdicts: not supported = upper 95% bound below β*; supported = lower bound at or above β*; otherwise not determinable. Implied change: change in resistant BSI incidence implied by the largest total-consumption β_cum (0 if that estimate is negative). P(β_cum ≥ β*) is the share of bootstrap replicates (0 means fewer than 1 in 499). All analyses in this table are post hoc.")
save(pd.DataFrame(rows_s3), "tableS3_targets_alternative",
     "Table S3. Required-coefficient verdicts under alternative identification and samples, and the pre-registered scenario",
     "Pre-registered verdicts: coherent = upper bootstrap bound at or below target; incoherent = lower bound above target; else indeterminate.")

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
save(pd.DataFrame(rows), "table4_locked_test", notes="MAE: mean absolute error of the resistant percentage. For 3GC-R E. coli, tuning selected exponential-smoothing parameters equivalent to persistence, so the two rows are identical. Gradient boosting uses lagged consumption. Nested rows (post hoc): MAE of the consumption model minus MAE of the fixed-effects model without consumption under each of 15 shared year-effect extrapolation settings (negative = consumption improves the forecast).", caption= "Table 4. Out-of-sample accuracy on the locked test period 2020–2024 (models fitted to 2019 and earlier)")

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
