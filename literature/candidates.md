# E.2 Candidate research directions (2026-12-01)

All candidates are population/patient-level (A.2) and pass the Part B2 boundary unless marked.
Journal: Frontiers in Public Health, Infectious Diseases: Epidemiology and Prevention (IDEP).
Frontiers policy: computational studies of public data need independent validation.
Evidence for "closest work" comes from `literature/search_log.csv` / `search_hits.jsonl`.

Scores 1–5: Imp = importance/decision relevance; Gap = gap reality; Data = open data feasibility;
Nov = novelty opportunity; Risk = (5 = low) leakage/confounding/reviewer risk; Fit = IDEP fit.
Total = mean.

| # | Direction | Sub-area | Closest existing work | Data (access) | Imp | Gap | Data | Nov | Risk | Fit | Total | B2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Coherence of the EU 2030 targets: would meeting the consumption target deliver the resistance-incidence targets? Lagged, asymmetric (rise vs fall) country-panel models of consumption → resistant BSI incidence, validated out-of-sample, then target scenarios | stewardship/policy | ECDC Euro Surveill 2026 (progress, separate indicators); Naunyn-Schmiedeberg's 2025 (consumption ARIMA only); J Antibiot 2023 (asymmetry, % only); PLoS Med 2026 (global elasticities, 10% counterfactual, prevalence %) | EARS-Net + ESAC-Net via ECDC Atlas/website (open) | 5 | 4 | 4 | 4 | 3 | 5 | 4.17 | pass: country-year aggregates |
| 2 | Early-warning of substantial resistance increases in EARS-Net (event prediction, probabilistic) across pathogen–drug–country series | surveillance | Stud Health Technol Inform 2026 (pooled event-based EARS-Net) | EARS-Net (open) | 4 | 3 | 5 | 3 | 4 | 5 | 4.00 | pass |
| 3 | Hysteresis: does resistance fall after consumption falls? Event-study of large national consumption declines (e.g., fluoroquinolone EMA 2018/2019 restrictions) with synthetic control | stewardship | J Antibiot 2023; PLoS Pathog 2025 (equilibria); FQ-restriction ITS studies (single country) | ESAC-Net + EARS-Net (open) | 5 | 4 | 4 | 4 | 3 | 5 | 4.17 | pass |
| 4 | Effect of the 2018–2019 EMA fluoroquinolone restriction on FQ consumption and FQ-resistant E. coli/K. pneumoniae across EU (multi-country ITS / synthetic control) | stewardship | national ITS studies (e.g., single-country prescribing) | ESAC-Net ATC J01MA + EARS-Net (open) | 4 | 4 | 4 | 4 | 3 | 5 | 4.00 | pass |
| 5 | Surveillance representativeness: blood-culture sampling intensity vs reported resistance % in EARS-Net | surveillance design | CMI 2018 culturing rate; J Infect 2020 low blood culture usage | EARS-Net denominators (partially public, uncertain) | 4 | 4 | 2 | 4 | 3 | 5 | 3.67 | pass |
| 6 | One Health: veterinary sales (ESVAC) vs human resistant BSI incidence across countries with temporal validation | One Health | JIACRA I–IV (2015–2024), Lancet Planet Health 2023 | ESVAC (EMA host currently blocked), EARS-Net | 4 | 2 | 3 | 2 | 2 | 5 | 3.00 | pass |
| 7 | Forecasting EU 2030 resistance-target indicators with hierarchical Bayesian models and calibrated intervals | surveillance | ECDC target monitoring; Naunyn 2025 (consumption only) | EARS-Net | 4 | 3 | 4 | 3 | 4 | 5 | 3.83 | pass |
| 8 | Global elasticity of resistance to AWaRe-class consumption (GLASS + IQVIA) | stewardship | PLoS Med 2026; Lancet Glob Health 2025 | IQVIA MIDAS restricted | 4 | 2 | 1 | 2 | 2 | 4 | 2.50 | pass |
| 9 | Empiric-therapy resistance prediction (UTI/BSI) from MIMIC-IV with temporal validation and decision curves | clinical prediction | many (Yelin 2019, Kanjilal 2020, Corbin 2022) | MIMIC-IV credentialed (HUMAN BLOCKER) | 5 | 2 | 2 | 2 | 3 | 2 | 2.67 | pass; IDEP may transfer as too clinical |
| 10 | WISCA-based empiric-coverage benchmarking across EU countries from EARS-Net | stewardship/clinical | WISCA literature (n=30) | EARS-Net lacks syndromic data | 3 | 3 | 2 | 3 | 3 | 3 | 2.83 | pass |
| 11 | COVID-19 disruption of consumption–resistance coupling (2020–2022) across EU | stewardship | CMI 2025 TS; national studies | ESAC-Net + EARS-Net | 3 | 2 | 4 | 2 | 3 | 5 | 3.17 | pass |
| 12 | Meta-research: reproducibility and reporting of ecological consumption–resistance studies (PROBAST-like / RECORD adherence) | meta-research | BMC ID 2014 meta-analysis; JAC-AMR 2023 lag review | published papers (open) | 3 | 3 | 5 | 3 | 4 | 3 | 3.50 | pass |
| 13 | Socio-economic/governance determinants of resistance across Europe with causal panel methods | determinants | Globalization & Health 2023; Lancet Planet Health 2018 | EARS-Net + World Bank/Eurostat | 3 | 2 | 4 | 2 | 2 | 4 | 2.83 | pass |
| 14 | Temperature and resistance in Europe: replication with panel fixed effects and placebo tests | determinants | Eurosurveillance 2020; Lancet RH-WP 2022 | EARS-Net + climate (open) | 3 | 3 | 4 | 3 | 3 | 4 | 3.33 | pass |
| 15 | Burden/economics: projected attributable BSI deaths under EU target scenarios | burden/economics | Lancet 2024 GRAM forecasts; Lancet Public Health 2022 WHO Europe burden | EARS-Net + published attributable-mortality estimates | 4 | 3 | 3 | 3 | 2 | 4 | 3.17 | pass |
| 16 | Age/sex-specific resistance trajectories and demographic projection | surveillance | PLoS Med 2024 & 2025 (age/sex EARS-Net; demographic projections) | EARS-Net TESSy restricted | 3 | 1 | 2 | 1 | 3 | 5 | 2.50 | pass |
| 17 | Genomic markers of resistance spread / gene-level prioritisation | — | — | — | — | — | — | — | — | — | — | FAIL: out of biosafety scope (gene/mutation level) |

## Ranking (passing B2), by Total
1 (4.17), 3 (4.17), 2 (4.00), 4 (4.00), 7 (3.83), 5 (3.67), 12 (3.50), 14 (3.33), 11 (3.17), 15 (3.17), 6 (3.00), 10, 13 (2.83), 9 (2.67), 8, 16 (2.50).

## Sibling separation (E.2b)
Siblings fyp_1 and fyp_3 had no topic at check time (STATE/siblings.md). Rule E.2b.4 ("position ((N−1) mod k)+1")
applies only when siblings cannot be read; they can, so amr_2 chooses on merit while avoiding the surveillance-forecasting
sub-area (candidates 2 and 7), which a surveillance-first sibling is most likely to choose. Candidates 1, 3 and 4 share
data (ESAC-Net + EARS-Net) and are merged into one study design in E.3 if they survive.

## E.3 kill test — top 3 (1, 3, 4)

### Candidate 1 — coherence of EU 2030 consumption and resistance targets
- Only a combination of known parts? Partly (panel regression + scenarios), but the question (do the paired targets
  cohere?) is unasked; ECDC monitors indicators separately. Novel element must be the target-coherence test with
  validated, asymmetric lag models. SURVIVES conditionally.
- Simpler method as good? Must be tested: naive persistence, country-specific linear trend, ARIMA, pooled OLS are
  pre-registered baselines; if they forecast equally well, the scenario conclusions must say so.
- Gap real? Yes: Council Recommendation 2023/C 220/01 sets consumption and resistance targets jointly with no published
  quantitative link (to confirm in E.5).
- Data too small/biased? ~30 countries × ~15–20 years × 3 bug–drug pairs. Small N of countries; EARS-Net coverage and
  blood-culture rates differ by country (testing bias) → country fixed effects absorb time-invariant differences;
  time-varying coverage is a limitation and sensitivity analysis (restrict to countries with stable/high coverage).
- Confounding? Ecological; addressed by two-way fixed effects (country, year), lagged exposure, placebo "lead" test
  (future consumption should not predict current resistance), negative-control exposure. No causal claim beyond
  "conditional association"; scenario outputs described as model-based projections.
- Survive statistics? Unknown — that is the research question; a null for consumption→incidence is itself
  decision-relevant (targets incoherent) and pre-registered as a valid outcome.
- Generalise? Validation on held-out later years (locked 2022–2024) and leave-country-out; independent dataset
  (WHO GLASS / CAESAR non-EU European countries) if obtainable.
- Research vs engineering? Research (policy question). Depth sufficient: 3 targets, lag/asymmetry analysis, scenarios.
- B2: country-year aggregates only. PASS.
VERDICT: SURVIVES (primary).

### Candidate 3 — hysteresis of resistance after consumption falls
- Overlaps J Antibiot 2023 (asymmetry finding) and PLoS Pathog 2025 (equilibria). As a standalone paper it risks
  being a replication. Kept as a component (asymmetric response) of candidate 1. KILLED as standalone.

### Candidate 4 — EMA 2018/2019 fluoroquinolone restriction, multi-country
- Strong quasi-experiment, but exposure (restriction) applied to all EU countries simultaneously → no untreated
  control within EU; synthetic control impossible without non-EU donors; FQ-resistance outcome confounded by
  co-selection and clonal (ST131) dynamics. Effect on resistance within 4–5 years likely undetectable (hysteresis).
  KILLED as standalone; FQ consumption drop used as a natural "downward shock" check inside candidate 1.

Survivor: candidate 1 (with 3 and 4 folded in as pre-registered secondary analyses).
