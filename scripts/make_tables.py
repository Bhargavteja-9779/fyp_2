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
                 "Isolates (development)": a["n_isolates"], "Country-years (held-out test)": t.get("n", "")})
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
                 "Total J01, β_cum (95% CI, cluster bootstrap)": ci(a["beta_cum"], a["boot_lo"], a["boot_hi"]),
                 "Cluster-robust t(G−1) 95% CI": f"{a['lo']:.2f} to {a['hi']:.2f}",
                 "Holm-adjusted p (two-sided)": f"{a['p_holm_t']:.3f}" if "p_holm_t" in a and p in ("MRSA", "3GCREC", "CRKP") else "exploratory",
                 "Asymmetry test β+ = β−: p (Holm)": (f"{a['asym_p']:.2f} ({a['p_holm_asymmetry']:.2f})" if p in ("MRSA", "3GCREC", "CRKP") else f"{a['asym_p']:.2f}") if "asym_p" in a else "",
                 "Increases, β+": ci(a["beta_pos"], a["beta_pos_lo"], a["beta_pos_hi"]),
                 "Decreases, β−": ci(a["beta_neg"], a["beta_neg_lo"], a["beta_neg_hi"]),
                 "Class-specific exposure (class): β_cum": (f"{cl[1]}: " + ci(c["beta_cum"], c["lo"], c["hi"])) if c and "beta_cum" in c else "",
                 "Non-EU GLASS, β_cum (bootstrap 95% CI)": ci(g["beta_cum"], g["boot_lo"], g["boot_hi"]) if g else ""})
save(pd.DataFrame(rows), "table2_associations",
     "Table 2. Within-country associations between log antibiotic consumption and log-odds of resistance, development period 2005–2019",
     "β_cum: cumulative coefficient over lags 0–2 (EU) or 0–1 (GLASS). Primary interval: percentile interval from 1 999 country-cluster bootstrap replicates, as the protocol specifies; cluster-robust intervals use a t distribution with G − 1 degrees of freedom. Holm-adjusted two-sided p (t reference) for the three target combinations only; the protocol hypothesis was a positive β_cum. β+ and β−: responses to cumulative rises and falls; the protocol-specified Wald test of β+ = β− is reported with Holm adjustment over the three target combinations (the comparison is weakly identified because the partial sums trend within countries). Class-specific exposures use 26–27 countries, 2009–2022 (exploratory).")

# Table 3 - required coefficient vs evidence (post hoc Amendments A1-A8)
rows, rows_s3 = [], []
for p in ("MRSA", "3GCREC", "CRKP"):
    q, s = M[f"a1.required.{p}"], M[f"scenario.{p}.symmetric"]
    bb, nyf, cm = M[f"a4.bstar_boot.{p}"], M[f"a3.noyearfe.{p}"], M[f"a2b.community.{p}"]
    pb, gs, md, sc = M[f"a7.primary_boot.{p}"], M[f"a7.gstar.{p}"], M[f"a8.mde.{p}"], M[f"a8.speccurve_perm.{p}"]
    ty = M["a7.tally_2x2"][p]

    def tl(c):
        v = ty[c]
        return f"{v['excluded']} / {v['not determinable']} / {v['supported']}"
    rows.append({"Pathogen–antimicrobial": LABEL[p], "2030 target (%)": s["target_pct"],
                 "Required β* (95% CI)": ci(q["beta_star"], bb["bstar_lo"], bb["bstar_hi"]),
                 "Estimated β_cum (bootstrap 95% CI); verdict": ci(pb["beta_cum"], pb["lo"], pb["hi"]) + f"; {pb['verdict'].replace('excluded', 'not supported')}",
                 "Effective clusters G* (of 20)": f"{gs['G_star']:.1f}",
                 "Levels: weighted; unweighted": "W " + tl("levels_weighted") + "; U " + tl("levels_unweighted"),
                 "Differences: weighted; unweighted": "W " + tl("differences_weighted") + "; U " + tl("differences_unweighted"),
                 "Model × weighting fits below β* (of 8)": f"{M[f'a13.summary.{p}']['excluded_boot']}",
                 "Pandemic 2019–2022 cross-country change coefficient (95% CI)": (ci(M[f"a14.pandemic.{p}"]["est"], M[f"a14.pandemic.{p}"]["lo"], M[f"a14.pandemic.{p}"]["hi"]) if f"a14.pandemic.{p}" in M else "not estimated"),
                 "Permutation p: protocol (primary model); specification curve": f"{M[f'sens.permutation.{p}']['perm_p']:.3f}; " + f"{M.get(f'a10.speccurve_perm999.{p}', sc)['p_two_sided']:.2f}"})
    rows_s3.append({"Pathogen–antimicrobial": LABEL[p],
                    "Without year effects, β_cum (95% CI); verdict": ci(nyf["beta_cum"], nyf["lo"], nyf["hi"]) + f"; {nyf['verdict']}",
                    "23 countries, community consumption; verdict": ci(cm["beta_cum"], cm["lo"], cm["hi"]) + f"; {cm['verdict']}",
                    "Excluding total-care/reimbursement countries, β_cum (95% CI)": ci(M[f"a1.excl_totalcare.{p}"]["est"], M[f"a1.excl_totalcare.{p}"]["lo"], M[f"a1.excl_totalcare.{p}"]["hi"]),
                    "Refit 2005–2024 (uses test years), β_cum (95% CI)": ci(M[f"a1.scenario_extra.{p}"]["fullperiod_beta"], M[f"a1.scenario_extra.{p}"]["fullperiod_lo"], M[f"a1.scenario_extra.{p}"]["fullperiod_hi"]),
                    "Protocol r*: consumption cut needed (%); share of replicates in which no cut suffices": (f"{s['required_reduction_pct']:.1f}" if s.get("required_reduction_pct") is not None else "none") + f"; {s['share_unreachable']:.2f}",
                    "Share of 499 bootstrap replicates with β_cum ≥ β*": (f"{bb['p_reachable']:.2f}" if bb["p_reachable"] > 0 else "< 0.002"),
                    "Protocol-specified scenario: implied change (%) (95% CI); verdict": ci(s["eu_change_pct"], s["lo_pct"], s["hi_pct"], 1) + f"; {s['verdict']}"})
save(pd.DataFrame(rows), "table3_targets",
     "Table 3. Coefficient required for a 20% cut in total consumption to meet each 2030 target, compared with the estimated coefficient (20 countries, 2005–2019; post hoc)",
     "β*: value of β_cum at which a linear 20% fall in total consumption from 2019 to 2030 gives the target change in resistant BSI incidence, relative to no cut (each country's fitted 2019 level held fixed; total BSI incidence assumed unaffected); 95% CI from 499 country-bootstrap replicates. Verdicts compare the 95% interval with β*: not supported = upper bound below β*; supported = lower bound at or above β*; otherwise not determinable. Primary-model interval: country-cluster bootstrap (protocol). Effective clusters: Carter–Schnepel–Steigerwald G*. Specification columns: W, weighted; U, unweighted; counts of specifications whose t(G−1) interval is below β* (not supported) / includes β* / is at or above β* (supported) (total consumption, primary sample, lags 0–1 and 0–2; levels: fixed-effects binomial models, weighted by isolates or unweighted; differences: first, 3-year and 5-year differences of the empirical logit, inverse-variance weighted or unweighted). Model × weighting fits: levels and country-trend models, each with isolate, √isolate, no and variance-component weights, bootstrap intervals (A13). Pandemic coefficient: across countries, change in the resistance logit 2019–2022 on the change in log consumption 2019–2021 (A14.6; uses held-out outcomes; mean fall in consumption about 16%). Permutation p: protocol-specified test of the primary β_cum against 999 reassignments of consumption series between countries, and the post hoc specification-curve test of the median β_cum across eight total-consumption specifications (999 permutations); both test β_cum = 0, not β*.")
save(pd.DataFrame(rows_s3), "tableS3_targets_alternative",
     "Table S3. Required-coefficient verdicts under alternative identification and samples, and the protocol-specified scenario",
     "Protocol-specified verdicts: coherent = upper bootstrap bound at or below target; incoherent = lower bound above target; else indeterminate.")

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
save(pd.DataFrame(rows), "table4_locked_test", notes="MAE: mean absolute error of the resistant percentage. For 3GC-R E. coli, tuning selected exponential-smoothing parameters equivalent to persistence, so the two rows are identical. Gradient boosting uses lagged consumption. Nested rows (post hoc): MAE of the consumption model minus MAE of the fixed-effects model without consumption under each of 15 shared year-effect extrapolation settings (negative = consumption improves the forecast).", caption= "Table 4. Out-of-sample accuracy on the held-out test period 2020–2024 (models fitted to 2019 and earlier)")

# Supplementary - reconciliation with Toprak Tuncer 2026
rows = []
for i in range(7):
    v = M.get(f"a9.reconcile.S{i}")
    if v:
        rows.append({"Step": v["label"], "Estimate (95% CI, t)": ci(v["est"], v["lo"], v["hi"], 3), "Countries": v["G"], "Country-years": v["n"]})
save(pd.DataFrame(rows), "tableS2_reconciliation",
     "Table S2. MRSA: from the specification of Toprak Tuncer et al. (2026) to the primary specification, one change at a time (post hoc; Amendment A9)",
     "S0*: log of the MRSA percentage on log total consumption with country and year effects (their model without their four covariates and with our consumption series); EU countries only. Intervals: cluster-robust, t(G−1). Uses 2020–2023 outcomes (logged). An earlier version of this table started from a linear specification that misdescribed the published model.")

# Supplementary - A7/A8 robustness (post hoc)
rows = []
for p in ("MRSA", "3GCREC", "CRKP"):
    def add(name, v, est="est"):
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": name,
                     "β_cum (95% CI)": ci(v[est], v["lo"], v["hi"]), "Verdict vs β*": v.get("verdict", "").replace("excluded", "not supported")})
    add("Weights capped at 1 000 isolates per country-year", M[f"a7.cap1000.{p}"])
    add("Years after a two-fold change in isolate counts dropped", M[f"a7.drop_steps.{p}"])
    add("Adjusted for testing intensity (isolates per 100 000)", M[f"a8.testing.{p}"])
    dy = M[f"a8.dynamic.{p}"]
    rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Dynamic model, long-run coefficient (ρ = {dy['rho']:.2f})",
                 "β_cum (95% CI)": ci(dy["beta_lr"], dy["lo"], dy["hi"]), "Verdict vs β*": ""})
    for y0 in (2010, 2012):
        sub = pd.read_csv(os.path.join(ROOT, "results", "a7_specs.csv"))
        for est, lab in (("fe_w", "isolate weights"), ("fe_sqrtw", "√isolate weights"), ("fe_uw", "unweighted"), ("fe_tw", "target weights")):
            r_ = sub[(sub["block"] == "A7.3") & (sub["pair"] == p) & (sub["estimator"] == est) & (sub["start"] == y0)].iloc[0]
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Start {y0}, {lab}",
                         "β_cum (95% CI)": ci(r_["est"], r_["lo"], r_["hi"]), "Verdict vs β*": r_["verdict"].replace("excluded", "not supported")})
    if p in ("MRSA", "3GCREC"):
        add("Community consumption, primary rows", M[f"a7.community_matched.{p}"])
        add("Community consumption, 23 countries", M[f"a7.community_all.{p}"])
        rv = M[f"a8.reverse.{p}"]
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": "Reverse direction: lagged resistance → change in log consumption",
                     "β_cum (95% CI)": ci(rv["est"], rv["lo"], rv["hi"], 3), "Verdict vs β*": ""})
    else:
        for lab in ("informative", "excl_EL", "excl_IT", "excl_EL_IT"):
            v = M[f"a7.crkp.{lab}"]
            add({"informative": f"Countries with ≥ 2% resistance in any year (n = {v['G']})", "excl_EL": "Excluding Greece",
                 "excl_IT": "Excluding Italy", "excl_EL_IT": "Excluding Greece and Italy"}[lab], v)
    tr = M.get(f"a11.trend.{p}")
    if tr:
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Country-specific linear trends (minimum detectable β_cum {tr['mde']:.2f})",
                     "β_cum (95% CI)": ci(tr["est"], tr["lo"], tr["hi"]), "Verdict vs β*": tr["verdict"].replace("excluded", "not supported")})
        ei, tg, ew = M[f"a11.excl_IT.{p}"], M[f"a11.tgstar.{p}"], M[f"a11.bstar_estweights.{p}"]
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Excluding Italy (β* recomputed: {ei['beta_star']:.2f})",
                     "β_cum (95% CI)": ci(ei["est"], ei["lo"], ei["hi"]), "Verdict vs β*": ei["verdict"].replace("excluded", "not supported")})
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Primary model, t interval with G* − 1 = {tg['df']:.1f} degrees of freedom",
                     "β_cum (95% CI)": ci(tg["est"], tg["lo"], tg["hi"]), "Verdict vs β*": tg["verdict"].replace("excluded", "not supported")})
    a13 = pd.read_csv(os.path.join(ROOT, "results", "a13_specs.csv")) if os.path.exists(os.path.join(ROOT, "results", "a13_specs.csv")) else None
    if a13 is not None:
        for _, r_ in a13[a13["pair"] == p].iterrows():
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"{'Levels' if r_['model'] == 'levels' else 'Country-trend'} model, {dict(N='isolate', sqrtN='√isolate', none='no', vc='variance-component')[r_['weights']]} weights (bootstrap CI)",
                         "β_cum (95% CI)": ci(r_["est"], r_["boot_lo"], r_["boot_hi"]), "Verdict vs β*": r_["verdict_boot"].replace("excluded", "not supported")})
    for key, lab in (("balanced", "Balanced panel 2008–2019 (β* recomputed)"), ("splice", "Country-specific consumption-vintage shifts (2012, 2019)"),
                     ("excl_coverage", "Excluding Italy, France and the Netherlands (coverage changes)"), ("reliability_corrected", "Corrected for exposure measurement error (reliability ratio)")):
        v = M.get(f"a14.{key}.{p}")
        if v:
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": lab, "β_cum (95% CI)": ci(v["est"], v["lo"], v["hi"]),
                         "Verdict vs β*": v["verdict"].replace("excluded", "not supported")})
    bi = M.get(f"a10.bstar_incidence.{p}")
    if bi:
        rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": "β* if the cut also changed total BSI incidence by −1% / −2% / −5% / +2%; β* with estimation-sample weights",
                     "β_cum (95% CI)": f"{bi['delta_m1']:.2f} / {bi['delta_m2']:.2f} / {bi['delta_m5']:.2f} / {bi['delta_p2']:.2f}; {M[f'a11.bstar_estweights.{p}']['beta_star']:.2f}",
                     "Verdict vs β*": ""})
    bv = M[f"a8.bstar_variants.{p}"]
    rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": "β* variants: primary; long-difference samples 2005/2010; estimated lag profile; 2017–2019 weights",
                 "β_cum (95% CI)": f"{bv['primary']:.2f}; {bv['longdiff_sample_2005']:.2f}/{bv['longdiff_sample_2010']:.2f}; {bv['lag_profile']:.2f}; {bv['weights_2017_2019']:.2f}",
                 "Verdict vs β*": ""})
    md = M[f"a8.mde.{p}"]
    rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": "Minimum detectable β_cum (80% power, primary model); verdict thresholds",
                 "β_cum (95% CI)": f"{md['mde']:.2f}; not supported if estimate < {md['excluded_if_est_below']:.2f}, supported if > {md['supported_if_est_above']:.2f}",
                 "Verdict vs β*": ""})
save(pd.DataFrame(rows), "tableS4_robustness_A7_A8",
     "Table S4. Additional robustness analyses added after the second round of AI-assisted self-critique (post hoc; Amendments A7, A8, A10, A11, A13 and A14; development period 2005–2019)",
     "Intervals cluster-robust with t(G−1) unless stated; the dynamic model uses a 499-replicate country bootstrap. Verdict: comparison of the interval with the primary β*. Target weights: each country's total weight proportional to its 2019 resistant isolates. Reverse-direction row: coefficient on the lagged resistance logit (not a β_cum).")

# Supplementary - sensitivity
rows = []
for k, v in sorted(M.items()):
    if k.startswith("sens.") and "beta_cum" in v:
        _, s, p = k.split(".")
        rows.append({"Analysis": s, "Pathogen–antimicrobial": LABEL.get(p, p), "β_cum (95% CI)": ci(v["beta_cum"], v["lo"], v["hi"]),
                     "Countries": v["n_countries"], "Country-years": v["n_rows"],
                     "Placebo leads (95% CI)": ci(v["lead"], v["lead_lo"], v["lead_hi"]) if "lead" in v else "",
                     "Permutation p": v.get("perm_p", "")})
for p in ("MRSA", "3GCREC", "CRKP"):
    for y0 in (2005, 2010):
        for w in ("ols", "wls"):
            v = M.get(f"a2.longdiff.{p}.{y0}_{w}")
            if v:
                rows.append({"Analysis": f"long difference {y0}–2019 ({w.upper()})", "Pathogen–antimicrobial": LABEL[p],
                             "β_cum (95% CI)": ci(v["est"], v["lo"], v["hi"]), "Countries": v["n"], "Country-years": "",
                             "Placebo leads (95% CI)": "", "Permutation p": ""})
save(pd.DataFrame(rows), "tableS1_sensitivity", "Table S1. Sensitivity and exploratory analyses (development period)")
# Supplementary - per-year MAE and differences vs persistence (A12)
f12 = os.path.join(ROOT, "results", "a12_mae_by_year.csv")
if os.path.exists(f12):
    y = pd.read_csv(f12)
    rows = []
    for p in ("MRSA", "3GCREC", "CRKP"):
        for m, nm in NAMES.items():
            s = y[(y["pair"] == p) & (y["model"] == m)].set_index("year")["mae_pp"]
            v, v2 = M.get(f"a12.vs_M0.{p}.{m}.all"), M.get(f"a12.vs_M0.{p}.{m}.2022_2024")
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Model": nm, **{str(k): f"{s[k]:.2f}" for k in s.index},
                         "Minus persistence, 2020–2024 (95% CI)": ci(v["diff_pp"], v["lo"], v["hi"]) if v else "reference",
                         "Minus persistence, 2022–2024 (95% CI)": ci(v2["diff_pp"], v2["lo"], v2["hi"]) if v2 else "reference"})
    save(pd.DataFrame(rows), "tableS5_forecast_by_year",
         "Table S5. Forecast error by year and paired differences from persistence, held-out period 2020–2024 (post hoc; Amendment A12)",
         "MAE in percentage points by forecast year. Paired differences: mean over country-years of the model's absolute error minus that of persistence; 95% intervals from 1 999 country-bootstrap replicates (negative = better than persistence). Gradient boosting averaged over its two seeds.")
# Supplementary - pandemic windows, placebo windows and calibration (A14.6, A15)
rows = []
for p in ("MRSA", "3GCREC"):
    for lab, nm in (("2019_2020_2021", "consumption 2019→2020, resistance 2019→2021"), ("2019_2021_2022", "consumption 2019→2021, resistance 2019→2022"),
                    ("2019_2021_2023", "consumption 2019→2021, resistance 2019→2023"), ("2019_2022_2024", "consumption 2019→2022, resistance 2019→2024")):
        w, u = M.get(f"a15.pandemic.{p}.{lab}_w"), M.get(f"a15.pandemic.{p}.{lab}_uw")
        if w:
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Pandemic: {nm}", "Isolate-weighted (95% CI)": ci(w["est"], w["lo"], w["hi"]),
                         "Unweighted (95% CI)": ci(u["est"], u["lo"], u["hi"]), "Note": f"mean change in log consumption {w['mean_dx']:.3f}; {w['n']} countries"})
    for wk, wl in (("w", "Isolate-weighted"), ("uw", "Unweighted")):
        pl = M.get(f"a15.placebo.{p}.{wk}")
        if pl:
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Placebo windows 2006–2019 ({wl.lower()}): median (range)",
                         "Isolate-weighted (95% CI)": f"{pl['median']:.2f} ({pl['min']:.2f} to {pl['max']:.2f})" if wk == "w" else "",
                         "Unweighted (95% CI)": f"{pl['median']:.2f} ({pl['min']:.2f} to {pl['max']:.2f})" if wk == "uw" else "",
                         "Note": f"{pl['n_windows']} windows; share ≥ pandemic 2022 coefficient {pl.get('share_ge_pandemic', float('nan')):.2f}"})
for p in ("MRSA", "3GCREC", "CRKP"):
    cb = M.get(f"a15.calibration.{p}")
    if cb:
        for k, nm in (("levels_N", "levels, isolate weights"), ("levels_none", "levels, unweighted"), ("trend_N", "country trends, isolate weights"), ("trend_none", "country trends, unweighted")):
            rows.append({"Pathogen–antimicrobial": LABEL[p], "Analysis": f"Simulation with true β_cum = β*: {nm}",
                         "Isolate-weighted (95% CI)": "", "Unweighted (95% CI)": "",
                         "Note": f"interval below β* {cb[k]['below']:.3f}; includes {cb[k]['includes']:.3f}; above {cb[k]['above']:.3f} ({cb['nsim']} data sets)"})
save(pd.DataFrame(rows), "tableS6_pandemic_calibration",
     "Table S6. Pandemic comparison across windows and weightings, pre-pandemic placebo windows, and simulation calibration of the verdicts (post hoc; Amendments A14 and A15)",
     "Pandemic and placebo rows: across-country regression of the change in the resistance logit on the change in log total consumption; HC3 intervals with t(n − 2); the intercept absorbs the common change, so the slope uses between-country differences in the change. Pandemic rows use held-out outcomes (logged). Simulation: data generated from the fitted primary model with β_cum = β* plus logit-normal extra variation (τ² from Amendment A13); a well-calibrated 95% interval would lie below β* in about 2.5% of data sets.")
print("tables written:", sorted(os.listdir(OUT)))
