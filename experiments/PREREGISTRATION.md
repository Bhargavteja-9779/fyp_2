# Pre-registration v1 — committed 2026-12-01 (tag `prereg-v1`)

Status at registration: EARS-Net resistance data downloaded and inspected for structure only (variables, years,
countries; one country's MRSA counts viewed to check format). Consumption data (ESAC-Net) NOT yet extracted. No
exposure–outcome association, model fit or forecast had been computed. Any later change goes in "Deviations".

## 1. Hypothesis
H1. Within EU/EEA countries, year-to-year changes in total human antibacterial consumption (ATC J01, DDD per
1 000 inhabitants per day) are positively associated with the resistant proportion of the three EU-target
bloodstream-infection (BSI) pathogen–drug pairs over the following 0–2 years, but the association is too weak for
the −20% consumption target alone to deliver the 2030 resistance-incidence targets (−15% MRSA, −10% 3GC-resistant
*E. coli*, −5% carbapenem-resistant *K. pneumoniae*), with the shortfall largest for carbapenem-resistant *K. pneumoniae*.

## 2. Research questions → analyses
- RQ1 (association). What is the within-country association (elasticity) between total J01 consumption and the
  log-odds of resistance for each target pair, accounting for lags 0–2? → Analysis A (primary model).
- RQ2 (asymmetry). Does resistance respond less to consumption decreases than to increases? → Analysis B.
- RQ3 (predictive validity). Does adding consumption improve out-of-sample forecasts of resistance over
  consumption-free baselines, in a locked later period that contains the 2020–2021 consumption drop and in an
  independent non-EU dataset? → Analyses C and D.
- RQ4 (target coherence). If each country follows a linear path to −20% consumption by 2030 (vs 2019), what change
  in resistant-BSI incidence is implied, and how does it compare with each resistance target? What consumption
  reduction would be needed for each target via consumption alone? → Analysis E.
- RQ5 (robustness). Are conclusions stable to lag length, exposure definition (sector/class), sample restrictions,
  covariates, country-specific trends and placebo tests? → Analysis F.

## 3. Data (versions pinned)
- Resistance: ECDC Surveillance Atlas, EARS-Net dataset `2025.AMR.YEARLY.SDW9` (Atlas dataset Id 2080),
  downloaded 2026-12-01, sha256 644176b2…99cf (data/raw_manifest.csv). Counts of resistant (R) and tested isolates
  from invasive (blood/CSF) isolates. Licence CC BY 4.0.
- Consumption: ESAC-Net values transcribed from ECDC annual epidemiological reports (newest vintage per
  country-year; provenance per value in data/derived/esac_consumption_long.csv). Primary exposure: total J01
  (community + hospital); where a country reports total care only, that total is used (flagged).
- Independent validation: WHO GHO indicators `AMR_INFECT_MRSA`, `AMR_INFECT_ECOLI` (GLASS, % resistant among BSI,
  2016–2023) and `GLASSAMC_TC` (total antibiotic consumption, DDD/1000/day, 2016–2024), restricted to countries
  NOT in EU/EEA/UK (to keep the set independent of EARS-Net/ESAC-Net).
- Population (for incidence translation): EARS-Net does not report surveillance population coverage; incidence
  is therefore handled by decomposition (Section 8), not by dividing isolate counts by population.

## 4. Units, inclusion and exclusion
- Unit of analysis: country-year for each pathogen–drug pair.
- Countries: EU/EEA countries reporting to both networks; Liechtenstein excluded (not in ESAC-Net); UK included
  for years reported to both networks.
- Years: 2005–2024 (earlier years excluded: early EARS-Net coverage and reporting were heterogeneous). If ESAC
  data for a country start later, its series starts later.
- Country-year included if ≥ 30 tested isolates for that pair and exposure available for lags 0–2.
- Pair–country series included in the model if ≥ 8 included years in the development period.
- 2025 EARS-Net values are excluded (consumption for 2025 unavailable; 2025 data may be provisional).

## 5. Pathogen–drug pairs and outcome definitions
Primary (EU targets): *S. aureus* meticillin-resistant (MRSA); *E. coli* resistant to third-generation
cephalosporins (3GCREC); *K. pneumoniae* resistant to carbapenems (CRKP).
Secondary: *E. coli* fluoroquinolone-R; *K. pneumoniae* 3GC-R; *P. aeruginosa* carbapenem-R; *Acinetobacter* spp.
carbapenem-R; *E. faecium* vancomycin-R.
Outcome: number resistant R out of N tested, as reported by EARS-Net (category R; I not counted as resistant).
Breakpoints: country laboratories used CLSI or EUCAST of the time; EARS-Net reports interpreted results. Breakpoint
heterogeneity is addressed by country fixed effects (time-invariant part) and a sensitivity analysis restricted
to 2011–2024 (after most laboratories adopted EUCAST) and one excluding 2019 onwards for *K. pneumoniae*
carbapenems (EUCAST 2019 category redefinition affects I, not R; check is a sensitivity only).

## 6. Exposure
x_ct = ln(total J01 DDD/1000/day). Lags 0, 1, 2 (primary). Effects summarised as the cumulative coefficient
β_cum = β0 + β1 + β2 (change in log-odds per unit change in log consumption sustained for 3 years).

## 7. Models
Analysis A (primary). Binomial GLM with logit link, quasi-likelihood overdispersion, weights N:
logit p_ct = α_c + γ_t + Σ_{l=0..2} β_l x_{c,t−l}
α_c country fixed effects; γ_t year fixed effects (common shocks, EU-wide breakpoint/reporting changes).
Inference: country-clustered standard errors (CR1) and wild cluster bootstrap (Rademacher weights, 1 999 replicates,
seed 20261201) for β_cum; the bootstrap CI is primary when they differ. Fitted separately per pair.
Analysis B (asymmetry). Partial-sum decomposition: x_ct = x_c,t0 + Σ Δ⁺ + Σ Δ⁻ (positive and negative year-on-year
changes); model with X⁺ and X⁻ cumulative sums at lags 0–2 replacing x; test β⁺_cum = β⁻_cum (Wald, cluster-robust).
Analysis C (temporal predictive validation, locked). Development: 2005–2019. Locked test: 2020–2024. Each model is
fitted on development data only and forecasts 2020–2024 using observed consumption (conditional forecasts; the
question is whether the exposure–response explains realised resistance). Metrics: mean absolute error in
percentage points of resistant proportion (primary), isolate-weighted MAE, coverage of 80% and 95% prediction
intervals (parametric bootstrap from the binomial-overdispersion model; empirical residual quantiles for ML),
log predictive score (binomial). Comparison per pair via paired differences in absolute error over country-years,
with cluster bootstrap CI (by country, 1 999 reps).
Models compared (identical data, same development period, same tuning budget of 20 configurations each, tuned
by rolling-origin inner validation within 2005–2019: train to year Y, validate Y+1..Y+3 for Y = 2013..2016):
 M0 persistence (last observed proportion);
 M1 country-specific linear trend on logit scale;
 M2 local-level/linear-trend exponential smoothing per series (ETS on logit);
 M3 two-way FE binomial model without consumption (country effects + year effects; future year effects
    extrapolated by the mean change over the last 3 development years);
 M4 gradient boosting (scikit-learn HistGradientBoostingRegressor) on logit p with lagged outcome, lagged
    consumption, country one-hot and year;
 M5 proposed: Analysis A model (FE + distributed-lag consumption), year effects extrapolated as in M3;
 M6 proposed asymmetric: Analysis B model.
 (Current practice for target monitoring = M0/M1-type extrapolation, as used in ECDC progress reports.)
Analysis D (independent validation, non-EU GLASS). Fit Analysis A model (lags 0–1 given short series) to WHO GLASS
non-EU country-years 2016–2023 for MRSA and 3GCREC (CRKP not available) using GLASS-AMC total consumption; outcome
is the reported %, modelled with a fractional logit (no counts available). Compare β_cum with the EU estimate
(difference and 95% CI). Also: temporal holdout 2022–2023 with models fitted to 2016–2021 (M0, M1, M3, M5).
Analysis E (target scenarios). For each country with 2019 data: scenario S1 consumption declines linearly from
2019 level to 0.8 × 2019 by 2030; counterfactual S0 consumption held at the 2019 level. Predicted p_c,2030 under S1
and S0 from Analysis A (development fit), all other terms equal (country effect, year effect frozen at 2019).
Consumption-attributable relative change in resistant-BSI incidence for country c:
 ΔR_c = p_c,2030(S1)/p_c,2030(S0) − 1, under the assumption that total BSI incidence (resistant + susceptible) is
 unaffected by consumption. EU-level: weighted by 2019 resistant isolate counts (sensitivity: population weights).
 Compare ΔR_EU with target (−15%, −10%, −5%). Uncertainty: cluster bootstrap over countries (1 999 reps).
 Inverse problem: consumption reduction r* such that ΔR_EU = target; report r* with bootstrap CI and the share of
 bootstrap replicates with r* ≤ 20%.
 Supplementary: S2 = asymmetric model (decrease coefficients), S3 = full-period (2005–2024) refit.
Analysis F (robustness/sensitivity; all on development data unless stated): lags 0–1 and 0–4; level exposure
(DDD) instead of log; community-only and hospital-only exposure; class-specific exposure where available
(J01D for 3GCREC/CRKP, J01M for E. coli FQ-R, J01C/J01F for MRSA); country-specific linear trends added;
covariate adjustment (ln GDP per capita, if obtainable from an open source); excluding countries with total-care-only
or reimbursement-only consumption data; restricted to 2011–2024; minimum isolates 100; leave-one-country-out
influence on β_cum; placebo leads (x_{t+1}, x_{t+2} added — expect null); permutation placebo (consumption series
randomly reassigned across countries, 999 permutations, seed 20261202).

## 8. Confounding (DAG, text form)
Consumption_t → Resistance_t+l. Common causes: health-system/infection-control capacity (IPC), economic
development, population age structure, surveillance coverage/testing intensity, laboratory standards. Time-invariant
components absorbed by country FE; EU-wide shocks by year FE. Time-varying IPC and testing intensity remain
unmeasured → ecological, conditional association; no causal claim. Reverse causation (resistance → broader
consumption) is possible; placebo leads diagnose it. Interpretation will use "associated with"/"implied by the
model", never "caused".

## 9. Multiplicity
Three primary pairs: Holm correction for the three β_cum tests (H0: β_cum = 0) and for the three asymmetry tests.
Secondary pairs and sensitivity analyses reported as estimates with 95% CIs, unadjusted, labelled exploratory.

## 10. Missing data
No imputation of outcome or exposure. Country-years lacking either are excluded; numbers excluded at each step are
reported in the flow diagram. Sensitivity: none planned beyond restriction analyses.

## 11. Seeds
Bootstrap seed 20261201; permutation seed 20261202; ML seeds 0–9 (M4 reported as mean ± SD over 10 seeds).

## 12. Stopping rules and failure criteria
- RQ1 "supported" if Holm-adjusted p < 0.05 and β_cum > 0; "not supported" otherwise (reported as a null).
- RQ3: consumption "adds predictive value" for a pair if M5 or M6 MAE is lower than the best consumption-free model
  (M0–M3) with the 95% CI of the paired difference excluding 0. Otherwise reported as no added value.
- RQ4: "targets coherent" for a pair if the upper 95% bound of ΔR_EU is below (more negative than or equal to) the
  target reduction; "incoherent" if the lower 95% bound is above it; else "indeterminate".
- Failure of the study as designed: fewer than 15 countries with ≥ 8 development years for a primary pair → that
  pair is reported descriptively only.
- Locked test (2020–2024) and the independent GLASS holdout are evaluated only in release runs; every access is
  logged in results/test_access_log.csv; `run_all.py` refuses without `--release --reason`.

## 13. Reporting
STROBE + RECORD (routinely collected aggregated data) checklist as supplementary material; TRIPOD+AI items
used where relevant to the forecasting comparison.

## Deviations
(dated entries below)
- 2026-12-01 (before any data analysis; consumption not yet extracted): the wild cluster bootstrap in Analysis A is
  replaced by a country-level pairs cluster bootstrap (resample countries with replacement, refit the GLM, 1 999
  replicates, seed 20261201, percentile CI). Reason: the wild cluster bootstrap is defined for linear models; its
  score-based variant for GLMs with many fixed effects is not implemented in the pinned software, and an ad hoc
  version would be harder to verify. CR1 cluster-robust intervals are reported alongside.
- 2026-12-01 (before any data analysis): Analysis D details fixed. GLASS outcome is a reported percentage, modelled
  as a fractional logit (quasi-binomial GLM on proportion with pseudo-denominator 100, scale by Pearson X2), country
  and year fixed effects, lags 0–1. Countries with ≥ 4 country-years having current and previous-year consumption.
  The EU comparator for β_cum is the EU lags 0–1 sensitivity model ("lags01") for like-for-like comparison.
  GLASS holdout (fit ≤ 2021, forecast 2022–2023) uses fixed, untuned configurations: M0; M1 window 5, φ=1;
  M3 and M5 year-effect extrapolation k=3, φ=1. Interval widths are not evaluated for GLASS (MAE only).
- 2026-12-01 (before any data analysis): prediction intervals for all EU models use horizon-specific SDs of
  logit-scale errors from the inner rolling-origin validation (one rule for all models), replacing the separate
  parametric/empirical rules in Analysis C, so that interval comparisons are like-for-like.
- 2026-12-01 (exposure construction, before any outcome analysis): ESAC-Net values are taken only from
  machine-readable sources (AER 2025 and AER 2021 PDF text tables; AER 2019 xlsx annex, with total = community +
  hospital where needed), newest vintage first (scripts/build_exposure.py → data/derived/esac_exposure_machine.csv).
  Values hand-transcribed from image-only report tables are used only as a cross-check (96% agree within 5%).
  Before 2010 fewer than 25 countries have total consumption, so in practice exposure series start 2008–2010
  and outcome years start 2010–2012 (covered by §4: "If ESAC data for a country start later, its series starts
  later"); the development period therefore spans roughly 2010–2019.
- 2026-12-01 (pipeline fix, before any results were viewed): exposure terms use each country's latest contiguous
  run of consumption years (isolated earlier years separated by a gap, e.g. NL 1997–2002, NO 1998, LV 2002,
  IT 2005, are dropped) so that the asymmetric partial sums have a single anchor and all models share one sample.
- 2026-12-01 (after viewing development-period association results for total J01): implemented the
  pre-registered class-specific sensitivity analyses (community J01D → 3GCREC, CRKP, 3GCRKP; J01M → FQREC;
  J01C and J01F → MRSA; class series 2009–2022 from xlsx annexes) and the pre-registered GDP covariate model
  (ln GDP per capita PPP, World Bank via Our World in Data). These were specified in v1 but not yet coded.
  ADDED, NOT pre-registered (exploratory, labelled as such): hospital carbapenem consumption (J01DH) for
  carbapenem-resistant K. pneumoniae, P. aeruginosa and Acinetobacter. Motivation: the total-J01 association for
  MRSA and 3GCREC was negative within countries, so a class-matched exposure is needed to interpret it.
- 2026-12-01 (before any forecast results): M4 (HistGradientBoostingRegressor) is deterministic at our sample size
  (early stopping is inactive below 10 000 rows, so random_state has no effect; verified: max prediction difference
  0.0 between seeds 0 and 7). M4 is therefore run with seeds 0 and 1 (to document determinism) instead of 10
  identical replicates; its SD over seeds is 0 by construction.

## Amendment A1 — 2026-12-02T08:28:21Z (after review cycle 1; before running any of the analyses below)
Status: all analyses in this amendment are POST HOC (motivated by reviewers' findings) and are reported as such.
A1.1 Required coefficient β*: for each target pair, the β_cum at which the Analysis E scenario (−20% linear path,
     development fit, 2019 resistant-isolate weights) yields exactly the target change; found by bisection holding
     all other fitted terms fixed. Verdict: "supported" if the lower 95% bound of β_cum ≥ β*; "contradicted" if the
     upper bound < β*; else "not determinable".
A1.2 Specification multiverse (development period, primary pairs): estimators {two-way FE quasi-binomial weighted
     (primary), unweighted, with country linear trends, first differences of empirical logits with year effects};
     exposures {total J01, community J01, hospital J01, class-matched}; lags {0–1, 0–2}; samples {pair's primary
     sample, rows with class exposure available}. Inference: country-clustered SE with t(G−1) reference. Report the
     distribution of β_cum and the share of specifications whose 95% CI lies above 0 and above β*.
A1.3 Reconciliation with Toprak Tuncer 2026 (MRSA): their specification (MRSA %, linear, total J01 DDD level,
     contemporaneous, country and year FE, unweighted, 2013–2023) on our data, then one change at a time towards our
     primary specification. Uses 2020–2023 outcome data (post-release; logged in results/test_access_log.csv).
A1.4 Nested forecast comparison: M5 vs M3 and M6 vs M3 (identical except consumption terms), paired absolute-error
     difference with country bootstrap, on all test years and on 2022–2024 (excluding the COVID years 2020–2021),
     computed from the released predictions; the earlier "best vs best" comparison is retained but labelled as
     selected on test performance.
A1.5 Previously pre-registered but not yet run: exclusion of countries with total-care-only or reimbursement-only
     consumption; CRKP excluding 2019 onwards; full-period (2005–2024) scenario refit (S3); population weights in
     Analysis E; GLASS minus EU β_cum difference with 95% CI. p-values for the primary tests use t(G−1).
A1.6 (2026-12-02, post hoc, after review R01-2/R02-4): class-specific exposures J01D (community) and J01M
     (community) for MRSA, the classes implicated by earlier European studies.

## Amendment A2 — 2026-12-02T18:26:49Z (after reviews R04–R07; before running the analyses below; all post hoc)
A2.1 β* sensitivity: equal country weights; immediate sustained −20% cut from 2020 instead of a linear path;
     lags 0–4 model (refitted β* and β_cum on its own sample).
A2.2 Multiverse verdict at the specification-set level: share of specifications whose upper 95% bound lies below
     β* (a one-sided test, at the 2.5% level, of β_cum < β*: "target not supported"), share whose lower bound is at
     or above β* ("supported"), remainder "not determinable"; reported together with point-estimate shares.
A2.3 Long-difference estimators: per country, change in empirical logit of resistance vs change in log total J01
     between 2010 and 2019 (all primary countries) and 2005 and 2019 (countries with data), OLS with HC3 errors,
     unweighted and isolate-weighted.
A2.4 Plain-language translation: EU-level change in resistant BSI incidence implied by a −20% cut at (i) the primary
     upper 95% bound and (ii) the largest estimate in the multiverse ("best case supported by the data").
A2.5 Influence of weighting: share of total binomial weight held by the three largest countries; primary model
     refitted without them.
A2.6 Descriptive: country-level change in total consumption vs change in resistant proportion, 2019 to 2024 (uses
     test-period outcomes descriptively; logged in the test-access log); Pearson and Spearman correlations.
A2.7 (2026-12-02T18:29:00Z, after R05; before running) Contiguity rule based on development years only (latest
     unbroken run within years ≤ 2019, extended forward while consecutive), so that test-period gaps cannot change
     development-sample membership (re-includes Cyprus); primary model and β* re-estimated as a sensitivity analysis.
A2.8 Wider country set: community J01 as exposure (available for countries reporting community data only), with
     its own β*, to include more of the 10 countries excluded from the primary analysis.
A2.9 β* recomputed on the class-specific sample (country-years with class data) so that multiverse specifications
     on that sample are compared with a β* for the same countries.

## Amendment A3 — 2026-12-02T18:33:01Z (after review R04; before running; post hoc)
A3.1 Nested forecast comparison with SHARED year-effect extrapolation: M5 and M6 evaluated with each of the 15 (k, φ)
     configurations of the M3 grid against M3 with the same configuration; report the range and the number of
     configurations in which the consumption model is better (locked test; logged).
A3.2 Identification without year fixed effects: country fixed effects plus a common linear year trend (so EU-wide
     changes in consumption contribute to β_cum); β_cum and β* reported for the target combinations.
A3.3 Multiverse verdict restricted to specifications with total J01 exposure (the exposure for which β* is defined).
A3.4 All reported confidence intervals recomputed from stored standard errors with a t(G−1) reference distribution.
Retrospective access record: the full-period scenario refit (A1.5) and the nested comparison (A1.4) used 2020–2024
outcomes at commit cc8665a (A1) without separate log entries; entries are added to the log, marked retrospective.

## Amendment A4 — 2026-12-03T03:19:13Z (after R10; before running; post hoc)
A4.1 Uncertainty in β*: country cluster bootstrap (499 replicates, seed 20261204) refitting the primary model and
     recomputing both β_cum and β* in each replicate; report the 95% interval of β* and the share of replicates in
     which β_cum ≥ β* (bootstrap probability that the target is reachable through consumption alone).
A4.2 Residual autocorrelation: within-country lag-1 correlation of Pearson residuals of the primary model (pooled),
     with a country-bootstrap 95% interval; cluster-robust standard errors already allow arbitrary within-country
     correlation.

## Amendment A5 — 2026-12-03T03:21:40Z (after R09/verifier; before running; post hoc, descriptive or sensitivity)
A5.1 Population share (2019) of the 20 analysed countries among the 30 EARS-Net countries.
A5.2 Descriptive 2019→2024 changes for all three target combinations (Supplementary Figure S1).
A5.3 Primary model excluding countries with documented consumption data-collection changes (EL, LU, PT, FI, IT).
A5.4 Splice agreement: median and maximum absolute relative difference of total J01 between report vintages for
     overlapping years.
A5.5 Support for the scenario: share of country-periods (2008–2019, any 11-year or shorter window) with a fall in
     total consumption of 20% or more.

## Amendment A6 — 2026-12-03T06:22:11Z (after R11; before running; post hoc)
A6.1 Verdicts by estimator class restricted to total-consumption specifications (levels FE weighted/unweighted,
     country trends, first differences) and long differences (2005/2010 × OLS/WLS): for each, whether the 95% CI
     supports, excludes or includes β*.
A6.2 Implied change at the largest total-consumption estimate (replacing the all-specification maximum).
A6.3 β* weighting diagnostics: share of 2019 resistant-isolate weight held by the largest country; β* with
     population weights (2019 population).
Timing note (A6): A6 was appended to this file in the same command that ran it, seconds before the run, and committed
together with its results, so its precedence cannot be verified from git history. The same applies to A1.6,
A2.7–A2.9, A4 and A5 (see REVIEW/review_R12.md). From Amendment A7 onwards each amendment is committed and pushed in
its own commit before the corresponding analysis is run.

## Amendment A7 — 2026-12-03T12:25:48Z (after review cycle 2, R14–R21; committed and pushed before any A7 code is written or run; post hoc; development data 2005–2019 only, no test-period outcomes)
A7.0 Correction of an undisclosed deviation (R21-1). The protocol (Analysis A) made the country-cluster bootstrap
     interval primary for β_cum when it differs from the cluster-robust interval; Amendment A3.4 recomputed all
     intervals with a t(G−1) reference and the manuscript then reported t intervals as primary without stating that
     this overrode the protocol rule. From A7 the primary β_cum intervals and the primary-specification verdicts
     (supported / excluded / not determinable relative to β*) use the bootstrap interval, as pre-specified; t(G−1)
     intervals are reported alongside. Holm-corrected p-values for H1 keep the t(G−1) reference (no bootstrap p was
     pre-specified). Multiverse specifications keep t(G−1) intervals (bootstrap for every specification was never
     pre-specified); this is stated.
A7.1 Pre-registered asymmetry tests (Analysis B, R21-2): Wald test of β⁺ = β⁻, raw and Holm-corrected over the three
     target combinations, reported in a table (values already computed by the assoc run).
A7.2 Weighting × differencing (R18-1): for total J01, lags 0–1 and 0–2, primary sample: (a) inverse-variance
     weighted first differences (weights 1/[v_t + v_{t−1}], v = 1/(R+0.5) + 1/(N−R+0.5)); (b) non-overlapping
     3-year and 5-year differences, unweighted and inverse-variance weighted. Verdicts tallied in a 2×2 table:
     levels/differences × weighted/unweighted.
A7.3 Window × weights (R18-3, R18-2): primary levels model (total J01, lags 0–2, country and year effects) with
     start year 2005, 2010 or 2012 (end 2019) × weights N (primary), √N, none, or target weights (each country's total
     weight proportional to its 2019 resistant isolates). β_cum, t(G−1) CI and verdict against the primary β*.
A7.4 Effective number of clusters (R16-2, R18-2): G* of Carter, Schnepel and Steigerwald (2017) for β_cum in the
     primary model, computed from the weighted design, for each target combination.
A7.5 Carbapenem-resistant K. pneumoniae (R16-2, R17-1, R18-5): primary model (i) restricted to informative
     countries (at least one development year with ≥ 2% resistance), CI with t(G_inf − 1); (ii) excluding Greece;
     (iii) excluding Italy; (iv) excluding both. β_cum, CI and verdict for each.
A7.6 Surveillance coverage (R17-1): primary model with (i) weights capped at 1 000 isolates per country-year and
     (ii) each country's years from the first year-on-year isolate-count increase or fall by a factor ≥ 2 onwards
     dropped; for all three target combinations.
A7.7 Sample composition (R18-4, R17-2): community J01 exposure on (i) the primary 20-country rows, and (ii) the
     primary rows plus, one at a time, each additional country with community series (add-one-in); MRSA and
     3GC-R E. coli. Descriptive comparison of included and excluded EARS-Net countries in 2019: median resistance
     (three target combinations), community consumption, isolates.
A7.8 Strict exogeneity (R16-1): the pre-registered lead placebo (x_{t+1} added) is reported for the target
     combinations next to the FE–FD contrast (values from existing runs).
Not done, with reasons: a random-coefficient model with partial pooling (R18-2(ii)), because country-specific slopes
from 8–15 years per country are weakly identified and the question concerns the EU aggregate; a wild cluster
restricted bootstrap for the binomial GLM (R16-2), for which no validated implementation is available to us — the
pairs cluster bootstrap and the A7.5 exclusions are used instead.
Seeds: bootstrap 20261201 (as protocol). Run: `python run_all.py --mode full --only a7`.

## Amendment A8 — 2026-12-03T15:15:59Z (after review cycle 2; committed and pushed before A8 code is written or run; post hoc; development data 2005–2019 only)
A8.1 Testing intensity (R18-9): primary model plus log(isolates tested per 100 000 population) as a country-year
     covariate (population from OWID); β_cum, t(G−1) CI and verdict against the primary β*.
A8.2 Reverse causation (R18-13): first difference of log total consumption regressed on the lagged resistance
     logit (country and year effects, cluster-robust, t(G−1)), for MRSA and 3GC-R E. coli.
A8.3 Dynamic model (R18-10): primary binomial model plus the lagged empirical logit of resistance; long-run
     coefficient β_LR = β_cum / (1 − ρ) with a cluster-bootstrap 95% interval (499 replicates, seed 20261205);
     Nickell bias with T ≈ 15 is acknowledged, so this is a sensitivity analysis only.
A8.4 β* matched to the sample of each estimator (R16-6, R16-11): β* recomputed (i) on the long-difference samples
     (2005 and 2010 start), (ii) with the primary model's estimated lag profile instead of equal spreading over lags
     (implied change at the estimated coefficients rescaled to sum to β), and (iii) with 2017–2019 mean resistant
     isolates as weights (R16-3).
A8.5 Precision (R16-8, R17-8): minimum detectable effect for β_cum at 80% power, two-sided 5%, MDE = (t_{0.975,G−1} +
     t_{0.80,G−1}) × SE, for each target combination and estimator class; and the region of β̂ that would have produced
     each verdict given the observed SE.
A8.6 Joint inference over specifications (R16-7, R18-12): specification-curve permutation test (Simonsohn et al.
     2020): exposure series permuted across countries (whole series, years aligned; 199 permutations, seed 20261206),
     all 20 total-consumption specifications refitted per permutation; p-value for the observed median β_cum.
Not done, with reasons: country-specific EUCAST adoption indicators (R17-4) because no compiled source of adoption
years by country and pathogen is openly available to us (stated as a limitation); joint multi-class models (R18-11)
because the class series cover fewer countries and are collinear with total (stated); Arellano–Bond GMM (R18-10)
because with 20 clusters instrument proliferation makes it unreliable (A8.3 used instead).
Run: `python run_all.py --mode full --only a8`.

## Amendment A9 — 2026-12-03T15:21:33Z (after R15; committed and pushed before A9 code is written or run; post hoc; uses 2020–2023 outcomes and is logged in the test-access log)
A9.1 Corrected reconciliation start point (R15-1): the published MRSA panel [Toprak Tuncer et al. 2026] modelled
     ln(MRSA %) on ln(total-care DDD) with country and year effects, 27 EU countries, 2013–2023, balanced, Driscoll–Kraay
     SEs, plus four covariates. Our Table S2 step S0 (linear % on DDD, 30 countries) misdescribed it. New step S0*:
     ln(MRSA %) ~ ln(DDD total) + country + year effects, OLS, EU-27 countries present in our data (Norway, Iceland and
     the UK removed), 2013–2023, cluster-robust by country (t(G−1)), without their covariates (not available to us); and
     S0*b the same on the balanced subset of countries observed in all 11 years. The remaining steps (S1–S6) are then
     re-run starting from S0*. Our total-consumption series is restricted to countries with community and hospital
     sectors (machine-readable); their dashboard total-care values for community-only reporters are not available to
     us in machine-readable form (R15-8; stated as a limitation).
Run: `python run_all.py --mode full --only a9 --release --reason "A9 corrected reconciliation"`.

## Amendment A10 — 2026-12-03T21:14:53Z (after R19; committed and pushed before A10 code is written or run; post hoc; development data only)
A10.1 Incidence translation (R19-4): β* recomputed assuming that a 20% cut also changes total BSI incidence of the
      pathogen by δ ∈ {−1%, −2%, −5%, +2%} by 2030, so the resistant proportion must change by (1 + target)/(1 + δ) − 1.
A10.2 Specification-curve permutation test (A8.6) repeated with 999 permutations (seed 20261207).
Run: `python run_all.py --mode full --only a10`.

## Amendment A11 — 2026-12-03T21:16:39Z (after R20; committed and pushed before A11 code is written or run; post hoc; development data only)
A11.1 Sign-independent comparison (R20-1, R20-8): verdicts against β* for the country-specific-trend model (protocol
      sensitivity analysis), with its minimum detectable β_cum, for the three target combinations.
A11.2 Heterogeneity of weights (R20-4): primary model β_cum and β* recomputed excluding Italy (51% of the 2019 MRSA
      β* weight); β* recomputed with each country's estimation weight share (isolates in the development panel) as
      weights, so that estimation and target weights refer to the same countries.
A11.3 Few effective clusters (R20-6): primary-model t intervals and verdicts with G* − 1 degrees of freedom instead
      of G − 1.
Run: `python run_all.py --mode full --only a11`.

## Amendment A12 — 2026-12-03T21:17:33Z (after verifier cycle 2 / R17-10 / R19-7; committed and pushed before A12 code is written or run; post hoc; reads the released 2020–2024 predictions and is logged in the test-access log)
A12.1 Per-year MAE (2020–2024) for every model and target combination, from the predictions saved by the release run
      (no refitting).
A12.2 Paired MAE difference of every model minus persistence (M0), all test years and 2022–2024, with a 95% country
      bootstrap interval (1 999 replicates, seed 20261208).
Run: `python run_all.py --mode full --only a12 --release --reason "A12 per-year MAE and paired differences"`.

## Amendment A13 — 2026-12-04T03:25:11Z (after R24/R25; committed and pushed before A13 code is written or run; post hoc; development data only)
A13.1 Weighting × model (R24, R25): for the three target combinations, the primary levels model and the country-trend
      model are fitted with four weightings: isolates N (primary), √N, none, and variance-component weights
      w = 1 / (1/(N·p̂(1−p̂)) + τ²) on the logit scale, where τ² is the between-country-year variance of the empirical
      logit beyond binomial variation, estimated by method of moments from the primary model's Pearson residuals.
      For each: β_cum, t(G−1) interval, country-cluster bootstrap 95% interval (499 replicates, seed 20261209), and
      verdict against the primary β* (using the bootstrap interval).
A13.2 Reporting rule fixed in advance: a "not supported" verdict is reported as weighting-independent only if it holds
      under all four weightings in both models; otherwise the text reports it as dependent on weighting.
Note: the country-trend model was promoted in A11 after its estimate was known (R24); A13 assesses it under
alternative weights and states this ordering.
Run: `python run_all.py --mode full --only a13`.

## Amendment A14 — 2026-12-04T03:26:09Z (after R24/R25; committed and pushed before A14 code is written or run; post hoc)
Development data only (A14.1–A14.5):
A14.1 Identifying variation (R24-4): SD of log total consumption after removing country and year effects, compared
      with the 20% cut (|log 0.8| = 0.223); share of country-years whose residual exceeds 0.223 in absolute value.
A14.2 Balanced panel (R25-4): primary model and β* on countries observed in every development year 2008–2019.
A14.3 Splice indicators (R25-3): primary model plus country-specific level shifts from 2012 and from 2019 in
      consumption-series vintage (country × [year ≥ 2012] and country × [year ≥ 2019] as covariates).
A14.4 Measurement error (R24-5): reliability ratio λ = 1 − σ²_u / σ²_x̃, where σ²_u is the variance of log differences
      between overlapping report vintages (halved, as each value has its own error) and σ²_x̃ the residual variance of x
      after country and year effects; reliability-corrected β_cum = β_cum / λ for the primary model.
A14.5 Coverage (R25-7): primary model excluding Italy, France and the Netherlands (documented EARS-Net coverage changes).
Uses 2019–2022 outcomes, logged in the test-access log (A14.6):
A14.6 Pandemic natural experiment (R25-6): across countries, change in the MRSA (and 3GC-R E. coli) empirical logit from
      2019 to 2022 regressed on the change in log total consumption from 2019 to 2021 (lag 1), net of the EU-wide mean
      change (intercept), weighted by isolates; coefficient with HC3 95% CI compared with β* and the primary estimate.
Run: `python run_all.py --mode full --only a14 --release --reason "A14 robustness incl. pandemic natural experiment"`.

## Amendment A15 — 2026-12-04T09:25:57Z (after R26–R29; committed and pushed before A15 code is written or run; post hoc)
Note (R29): the pandemic comparison (A14.6) was specified after the 2019–2024 outcomes had been seen in the release
run; A15.1–A15.2 report all windows and weightings so that it can be judged against comparable periods.
A15.1 Pandemic comparison variants (uses held-out outcomes; logged): cross-country regression of the change in the
      resistance logit on the change in log total consumption, with isolate weights and unweighted, for windows
      (consumption 2019→2020, resistance 2019→2021), (2019→2021, 2019→2022) [A14.6], (2019→2021, 2019→2023) and
      (2019→2022, 2019→2024); MRSA and 3GC-R E. coli; HC3 intervals with t(n−2).
A15.2 Placebo windows (development data): the same regression for every pre-pandemic window with consumption change
      over years t0→t0+2 and resistance change over t0→t0+3, t0 = 2006…2016, both weightings; the distribution of
      coefficients and the share of windows whose coefficient is at least the pandemic coefficient.
A15.3 Simulation calibration (development data): 200 data sets generated from the primary model's fitted country
      and year effects with β_cum fixed at β* (equal lag spreading), binomial sampling at the observed N plus logit-
      normal noise with the A13 τ²; each analysed with the primary (isolate-weighted) and country-trend models,
      isolate-weighted and unweighted; share of data sets in which the 95% t(G−1) interval lies below β* (false
      "not supported"), includes it, or lies above it. Seed 20261210.
A15.4 Spain (R28): community-consumption model in the 23-country set excluding Spain, and excluding Spain's years
      from 2016 (data-source change).
Run: `python run_all.py --mode full --only a15 --release --reason "A15 pandemic variants and calibration"`.
