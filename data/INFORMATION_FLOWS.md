# Information flows from the held-out period (complements LEAKAGE_AUDIT.md)

LEAKAGE_AUDIT.md checks mechanically that the development rows (2005–2019) and the test rows (2020–2024) do not
overlap and that models are fitted on development rows only. Those checks cannot fail by construction. This file
lists the ways information from 2020 onwards did, or could, reach the analysis, with impact and mitigation.

| # | Information flow | Impact | Mitigation / disclosure |
|---|---|---|---|
| 1 | Country eligibility used each country's latest unbroken consumption run, which for Cyprus was truncated by a 2023 gap | Cyprus excluded from the primary sample because of post-2019 data | Re-run with runs defined on development years only (Amendment A2.7; Cyprus re-included); Methods 2.3 and 2.8 |
| 2 | GLASS country eligibility defined on all years including the 2022–2023 holdout | GLASS holdout not strictly prospective | GLASS is an exploratory comparison only; Methods 2.7 |
| 3 | The required-coefficient framing and later post hoc analyses were chosen after the held-out results were known | Forking paths in the secondary analyses | All labelled post hoc; protocol scenario verdicts reported (Table S3); amendments A7–A15 committed before running (commit order only) |
| 4 | Analyses that read 2020–2024 outcomes after the release run: reconciliation (3 runs, 2 failed), nested forecast comparisons, full-period refit, descriptive 2019–2024 changes, corrected reconciliation (A9), per-year MAE from released predictions (A12), pandemic 2019–2022 comparison (A14.6) and its window/weighting variants (A15.1) | Test outcomes seen repeatedly | Each logged in results/test_access_log.csv (12 entries, one retrospective; see results/test_access_log_notes.md); none changed the primary model specification |
| 5 | Figure 5 and Supplementary Figure S1 display 2020–2024 outcomes | Descriptive only | No model fitted; stated in Methods 2.10 |
| 6 | The EARS-Net vintage used (2025 release, downloaded 2026) contains retrospective corrections to development years | A forecaster in 2019 would have had different development data | Stated as a limitation (Discussion) |
| 7 | ESAC-Net consumption for 2019 onwards comes from the 2025 report, which may revise earlier vintages | Development exposure partly from a post-2019 vintage | Splice agreement quantified (Methods 2.2; A5.4); limitation stated |
| 8 | Tuning used rolling origins 2013–2016 within development years only | None | — |

Attrition of test rows: test-period country-years per combination are in Table 1 (column "Country-years (held-out test)").

| 9 | The pandemic comparison (A14.6) was specified after the 2019–2024 outcomes had been seen | Window choice could be outcome-driven | A15 reports all windows, both weightings and pre-pandemic placebo windows (Table S6) |
