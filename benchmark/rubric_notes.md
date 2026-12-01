# Rubric notes (21 Frontiers in Public Health reference papers, all scored from full text)

Scores are novelty/gap/data/baselines/sensitivity/statistics/robustness/insight/reproducibility/significance/clarity. Word, figure, table and reference counts are approximate and come from stripped HTML.

- REF01 (Pakistan AMR patient cost, 27): Prospective two-hospital BSI cohort with 80 cases and 117 controls. The cost question is novel locally, but n is small, comparisons are unadjusted, and there is no sensitivity analysis. Data availability is on request only.
- REF02 (GBD Klebsiella LRTI, 25): Routine joinpoint/AAPC description of GBD 2021 with SDI and region strata. 204 countries but one source, no validation, and only a limitations paragraph. Reproducible only via GBD.
- REF03 (Bacteremia surveillance, 24): Narrative argument with a strong policy rationale and clear writing, but no data or analysis. It scores 1 on the empirical items.
- REF04 (Shaanxi antibiotic ITS, 29): Segmented regression on procurement data from 2,292 institutions, with autocorrelation checks and stratification by route and class. No control series, and data are on request.
- REF05 (CRKP ICU ML, 34): LASSO plus 7 algorithms (tuned by repeated CV), calibration, DCA and SHAP. Single centre, 63 events, split-sample only, no external validation, no code.
- REF06 (Serbia campaign, 32): National multi-year ITS with Prais-Winsten correction, bootstrap CIs, subgroup analyses and an exclude-COVID sensitivity analysis. No comparator country or series. Strong public-health significance.
- REF07 (EURGen-Net, 32): Describes a 37-country genomic survey design and rapid joint-analysis workflow. High significance and novelty as a protocol, but little quantitative evaluation.
- REF08 (Measurable NAP targets, 21): Perspective with a good gap argument and regional examples, but no empirical component.
- REF09 (Klebsiella ML Saudi, 25): About 10 models on single-city lab data. No external validation, no uncertainty on performance, no code. Predicts susceptibility but offers little insight.
- REF10 (One Health pharmacovigilance, 28): Novel One Health search across VigiBase and EudraVigilance Veterinary. Descriptive, with reporting bias acknowledged; no tests.
- REF11 (PV vs GLASS/EFSA, 34): Compares four sources across 91 countries with formal distribution tests. Has four stratified sensitivity analyses (income, search terms, recent years, food-producing species). Mostly a methodological comparison, but well controlled.
- REF12 (MRSA Rwanda, 22): Single-hospital descriptive study, with an adjusted mortality OR as the only inferential step. Low on data, novelty and robustness.
- REF13 (RedLabRA VRE Spain, 31): 86 hospitals, WGS of 317 isolates, cgMLST clusters and a risk-perception survey. No denominators or incidence, which the authors acknowledge.
- REF14 (AWaRe indicators, 26): Delphi/RAND comparison of two indicator sets. Appropriate method but panel-based, with no outcome data and limited statistics.
- REF15 (Shandong pre-antibiotic testing, 22): Ten-year descriptive trend with chi-square tests. No adjustment or sensitivity, and no data or code.
- REF16 (DRTB ARIMA, 23): GBD EAPC plus auto.arima forecast to 2030. One sensitivity analysis (excluding 1991-2008), with no alternative models or forecast validation.
- REF17 (Smoking MDR-TB, 25): GBD attribution with ARIMA and exponential-smoothing forecasts to 2050. Two forecasters but no hold-out evaluation.
- REF18 (MDR-TB spatiotemporal, 30): Joinpoint, Moran's I/Getis-Ord with Bonferroni, and Bayesian APC with LOOCV and credible intervals. Best statistics among the GBD papers.
- REF19 (MDRO hospital forecasting, 25): Four time-series models (SARIMA, ETS, Prophet, NNETAR) evaluated on a 2024 hold-out with residual diagnostics. Single hospital, short series, no code.
- REF20 (MDR/XDR-TB GBD, 25): Descriptive EAPC and fold changes with risk attribution. No sensitivity analysis, no forecasting.
- REF21 (UNGA 2030 AMR targets, 35): Quantifies all seven 2030 targets against WHO and GRAM data. Closest in topic to a policy-target model. Weakness is linear interpolation of the GRAM forecast, with no uncertainty propagation.

## Strongest three and what a population-level EU AMR policy-target model must match

The strongest three are REF21 (35), REF05 (34) and REF11 (34). REF06 and REF07 follow at 32.

REF21 shows that the target model needs several things. It needs an explicit, quantified policy target with a baseline (2019, a 10% reduction by 2030). It needs a status-quo trajectory compared against the target path, scenario variants, and a monitoring-gap analysis by region. It also needs the uncertainty it lacks: propagated intervals around forecasts and target-attainment probabilities.

REF05 sets the bar for modelling rigour. It uses a pre-specified split, several tuned baselines, calibration, decision-curve analysis and interpretability. A target model needs the same elements: multiple tuned comparators, a temporal or country hold-out, calibration of predicted versus observed, and explanations of drivers. It must also go beyond REF05 by adding external or leave-country-out validation.

REF11 shows how to triangulate several independent sources across many countries. It runs formal tests of agreement and pre-planned stratified sensitivity analyses (income group, time window, restricted subsets). A multi-country EU model needs the same cross-source reconciliation, such as EARS-Net versus ESAC-Net, and pre-specified sensitivity analyses.

REF06 is a close runner-up. It shows autocorrelation-corrected ITS with bootstrap CIs on national data. Across the set, almost no paper offers code or data (median reproducibility 2), so releasing code and configs would put a target model above the field.
