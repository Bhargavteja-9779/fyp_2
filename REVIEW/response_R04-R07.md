# Response to reviews R04–R07 and to cycle-1 items left open by the verifier

Manuscript version: v3 (commit tagged `review-R2`, see STATE/tags.md). New analyses: PREREGISTRATION.md Amendments
A2 (after R04–R07 were received; A2.1–A2.6), A2.7–A2.9 (after R05) and A3 (after R04), each written before running.
Numbers are in results/metrics.json (keys a2.*, a2b.*, a3.*). Authors do not close issues; statuses are proposals.

## Main changes
- Verdicts now rest on confidence intervals, not point estimates: "not supported" = upper 95% bound below β\*
  (equivalence-type, one-sided 2.5%), reported for all specifications and for total-J01 specifications (A2.2, A3.3).
- β\* reported with its range over equal weights, immediate cut and lags 0–4 (A2.1); plain-language best case
  (−10.4% MRSA, −8.9% 3GC-R E. coli) (A2.4).
- Identification: model with country effects and a common linear trend instead of year effects (A3.2): MRSA still not
  supported; 3GC-R E. coli not determinable — the E. coli conclusion is weakened throughout (title, abstract, §4, §5).
- Generalisation: claims limited to the 20 analysed countries (title, abstract, §4, §5); wider 23-country community
  sample reported (MRSA not determinable, E. coli not supported) (A2.8); Cyprus re-included with a dev-only
  contiguity rule (A2.7: no change).
- Forecasting: nested comparison with shared extrapolation settings (A3.1): consumption worsens MRSA and E. coli
  forecasts but improves carbapenem-resistant K. pneumoniae forecasts in all 15 settings — reported as such.
- Inference: all intervals t(G−1) from stored standard errors (A3.4); quasi-likelihood wording removed.
- Long differences (A2.3), weight influence (A2.5), descriptive 2019–2024 changes (A2.6) added.
- Access-share target and EU-aggregate nature of targets stated; IPC statements made conditional; reporting lag and
  annual re-assessment discussed.
- Unit tests 9 → 13 (β\* vs scenario, first differences, contiguity rules, bootstrap relabelling).

## Point-by-point (R04–R07)
| Issue | Action | Where | Proposed status |
|---|---|---|---|
| R04-1 | All intervals and p-values t(G−1) from stored SEs; tables/figures/text consistent | collect_results.py; Tables 2, S1; §2.4 | fixed |
| R04-2 | Identification stated; model without year effects added; E. coli conclusion weakened | §2.4, §2.6, §3.2–3.3, §4 | fixed |
| R04-3 | Nested comparison with shared (k, φ) across 15 settings | §2.5, §3.5, Table 4 | fixed |
| R04-4 | Verdicts by CI; total-J01 subset reported separately; Figure 3 caption notes β\* is defined for total consumption | §3.3, Table 3, Fig 3 | fixed |
| R04-5 | Dev-only contiguity sensitivity (re-includes CY), stated in §2.3 | §2.3, §3.2 | fixed |
| R04-6 | Test-selected comparison relabelled `test_cmp_selected_on_test.*` and not used in text | collect_results.py | fixed |
| R04-7 | Tuning grids described exactly; tuned extrapolation listed as deviation | §2.5, §2.10 | fixed |
| R04-8 | Quasi-likelihood claim removed from Methods | §2.4 | fixed |
| R04-9 | Reconciliation steps described exactly (S1 reported; 30 countries incl. NO, IS, UK) | §2.9, §3.2 | fixed |
| R04-10 | Retrospective log entries; §2.10 lists all post-release uses of 2020–2024 outcomes | test_access_log.csv; §2.10 | fixed |
| R04-11 | Fig 1 label (30 countries) and caption (pooled counts) corrected | Fig 1 | fixed |
| R04-12 | GLASS filter and holdout-based eligibility stated | §2.7 | fixed |
| R04-13 | J01D described as mainly cephalosporins; J01DH null reported | §3.4 | fixed |
| R04-14 | Four new tests | tests/test_pipeline.py | fixed |
| R04-15 | t intervals computed from stored SEs, not rounded endpoints | collect_results.py | fixed |
| R05-1 | CI-based shares (63/80, 52/64) and cannot-exclude counts reported | §3.3, Table 3 | fixed |
| R05-2 | Long-difference estimates reported with intervals; limited power stated | §3.2, §4 | fixed |
| R05-3 | Claims limited to 20 countries; 23-country community sample (MRSA not determinable) | Title, Abstract, §3.2–3.3, §4 | fixed |
| R05-4 | Leakage audit and split files regenerated for the analysed panel | data/LEAKAGE_AUDIT.md, data/splits | fixed |
| R05-5 | See R04-5 | §2.3 | fixed |
| R05-6 | Consumption breaks: total-care/reimbursement exclusion (A1.5) and data-source footnotes cited; limitation | §2.8, §4 | partially fixed (limitation) |
| R05-7 | Reviewer's stability analyses confirm robustness; isolate threshold 100 sensitivity in Table S1 | Table S1 | fixed (no change needed) |
| R05-8 | Deduplication stated as per protocol and unverifiable | §2.2 | limitation accepted |
| R05-9 | β\* stable across samples (1.02–1.09 MRSA; 0.63–0.65 E. coli) (A2.9); range reported | §3.3, Table 3 | fixed |
| R05-10 | GLASS called replication, not validation; β\* comparison caveated | §2.7, §3.6 | fixed |
| R05-11 | Staggered breakpoint transitions stated as not absorbed; 2011+ sensitivity | §2.3 | fixed (limitation) |
| R05-12 | Splice described (vintages and years) | §2.2 | fixed |
| R05-13 | Year-effect extrapolation in test noted; shared-setting nested comparison | §2.5 | fixed |
| R06-1 | Verdict renamed "not supported"; β\* lag/horizon sensitivity shows little dependence; short-run qualifier in title/abstract/conclusions | §2.6, §3.3, Abstract | fixed |
| R06-2 | Specification counts no longer used as votes; CI-based verdicts; primary verdict leads | §3.3 | fixed |
| R06-3 | Plain-language best-case changes reported; required-reduction quantity explained as superseded | §3.3, §4, Table 3 | fixed |
| R06-4 | See R05-3 | — | fixed |
| R06-5 | Uniform cut is the target definition (EU-wide −20%); heterogeneity across countries noted as limitation of scenario | §2.6 | partially fixed (justified) |
| R06-6 | Access target stated in §1 and §4; not analysable (series from 2019) | §1, §4 | fixed (limitation) |
| R06-7 | IPC statements now conditional ("probably", "could not test") | §4 | fixed |
| R06-8 | 2019–2024 changes described | §3.3 | fixed |
| R06-9 | Descriptive 2019–2024 change correlation reported | §3.3 | fixed |
| R06-10 | Reporting lag and annual re-assessment discussed | §4 | fixed |
| R06-11 | Runtime stated; derived tables and extraction report in repository; PDF extraction documented | §2.11 | partially fixed (repository DOI is human item) |
| R06-12 | ECDC-reported national incidence not available per country in machine-readable form; assumption and its direction stated | §2.3, §4 | limitation accepted |
| R06-13 | Access target and EU-aggregate nature stated | §1 | fixed |
| R06-14 | Forecast results now combination-specific; pandemic caveat | §3.5, §4 | fixed |
| R07-1 | See R05-1 | §3.3 | fixed |
| R07-2 | Multiverse-level and alternative-model verdicts reported alongside primary | §3.3, Table 3 | fixed |
| R07-3 | "Not supported" defined as an equivalence-type test; power limitation stated | §2.6, §4 | fixed |
| R07-4 | β\* range reported | Table 3, §3.3 | fixed |
| R07-5 | Lags 0–4 β\* and β_cum reported (A2.1) | metrics a2.bstar_sens.*; Table 3 | fixed |
| R07-6 | Conclusions say "total antibiotic consumption"; class-specific results reported | Title, §5 | fixed |
| R07-7 | β\* on class sample reported (A2.9); caption notes β\* defined for total consumption | Fig 3, §3.3 | fixed |
| R07-8 | See R04-1 | — | fixed |
| R07-9 | Extrapolation relative to observed within-country variation stated as limitation (power) | §4 | fixed (limitation) |
| R07-10 | Long differences added | §3.2 | fixed |
| R07-11 | Targets are relative changes; β\* uses each country's fitted 2019 level as baseline, matching the target definition | §2.6 | fixed (no change needed) |

## Cycle-1 items left open by the verifier
| Issue | Action | Proposed status |
|---|---|---|
| R00-1 | STROBE/RECORD checklist updated to v3 title and section numbers | fixed |
| R00-3 | Methods §2.1 now mentions AI use; model string remains for authors to attest | fixed except human attestation |
| R00-4 | GLASS sections renamed "Replication in non-EU countries" | fixed |
| R00-6 | §2.1 states the protocol was not externally registered; abstract says "pre-registered" only for the primary model | fixed |
| R00-10 | Official Journal has no DOI; citation gives OJ series, issue, date and pages | justified |
| R01-6 | Staggered breakpoint transitions stated in §2.3 | fixed |
| R01-8 | GLASS non-comparability stated in §2.7 | fixed |
| R02-3 | Singer et al. estimate cross-country elasticities for prevalence and deaths, not within-country log-odds coefficients; a numerical comparison would compare different estimands — explained in §4 paragraph 2 | justified |
| R02-6 | Rahman et al. report effects on resistance proportions per unit DDD in a different specification; the reconciliation (Table S2) shows how specification choices move estimates of this kind | justified |
| R03-5 | t(19) everywhere | fixed |
| R03-6 | Weight influence analysis (top-3 countries) and unweighted estimator | fixed |
| R03-7 | forecast.py docstring corrected | fixed |
| R03-9 | Asymmetry labelled weakly identified and exploratory (§2.4) | fixed |
| R03-10 | Placebo interval explicitly said not to exclude reverse timing of the size of β_cum | fixed |
| R03-11 | Interval rule described exactly in §2.5 | fixed |
| R03-13 | Path is the pre-registered linear path; immediate-cut variant of β\* reported (A2.1) | fixed |
