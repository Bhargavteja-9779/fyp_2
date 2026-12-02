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

# Table 3 - target scenarios
rows = []
for p in ("MRSA", "3GCREC", "CRKP"):
    for mod in ("symmetric", "asymmetric"):
        s = M.get(f"scenario.{p}.{mod}")
        if not s:
            continue
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Model": mod, "EU 2030 target (%)": s["target_pct"],
                     "Implied change with −20% consumption (%)": ci(s["eu_change_pct"], s["lo_pct"], s["hi_pct"], 1),
                     "P(meets target)": s["p_meets_target"], "Verdict": s["verdict"],
                     "Replicates where no reduction reaches target": s["share_unreachable"]})
save(pd.DataFrame(rows), "table3_scenarios",
     "Table 3. Change in resistant bloodstream-infection incidence implied by meeting the EU consumption target, by 2030")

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
save(pd.DataFrame(rows), "table4_locked_test", "Table 4. Out-of-sample accuracy on the locked test period 2020–2024 (models fitted to 2019 and earlier)")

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
