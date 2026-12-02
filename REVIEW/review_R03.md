# Review R03: statistician / epidemiologist

**Manuscript:** "Would cutting antibiotic consumption deliver the EU 2030 resistance targets? A country-panel analysis of European surveillance data" (`manuscript/manuscript_rendered.md`)

## Summary (3 sentences)
The authors fit two-way fixed-effects quasi-binomial models of EARS-Net resistant proportions (20 EU/EEA countries, 2005–2019) on log total J01 consumption at lags 0–2. They find negative cumulative coefficients for MRSA and 3GC-R *E. coli*, and an imprecise positive one for carbapenem-resistant *K. pneumoniae*. They turn these into 2030 "target coherence" verdicts, compare forecasts on a locked 2020–2024 period, and replicate in non-EU GLASS countries.

The pre-registration, test lock, access log and code make this unusually transparent. My main concern is that the headline sign of the primary estimate depends on the estimator. The scenario verdicts then pass that fragility, unchanged, into the abstract's policy numbers.

## What I re-computed
Scripts are in the scratchpad: `a.py`, `b.py` and `c.py`. They use the repository's own `build_panel`, `fe_fit` and `scenario_change` on the real data.
- I reproduced the primary estimates exactly: MRSA β_cum −1.971 (CR1 SE 0.530) and 3GC-R *E. coli* −0.991 (SE 0.358). Quasi-likelihood scale = 5.6 / 4.1 / 5.9 (MRSA / 3GCREC / CRKP).
- **First-difference estimator** (Δ empirical logit on Δx at lags 0–2 with year effects, country-clustered): MRSA **+0.48 (SE 0.49)**, 3GCREC −0.61 (0.64), CRKP +2.67 (1.55).
- **Unweighted empirical-logit two-way FE** (OLS, CR1): MRSA −1.17 (SE 0.74, p ≈ 0.11), 3GCREC −1.19 (0.57), CRKP +1.66 (2.09).
- **Scenario under the country-trend model** (point estimate, same `scenario_change`): MRSA **+1.4%** (vs +31.2% in the primary model) and 3GCREC +12.0%.
- **Small-cluster reference distribution:** two-sided p with t(19) instead of z gives 0.0014 for MRSA (z: 0.0002) and 0.012 for 3GCREC (z: 0.0056). Both remain significant after Holm.
- **Class-matched result on a common sample:** I restricted the analysis to the primary country-years (same countries and years as total J01). On that sample, J01D community → CRKP is **2.13 (−0.58 to 4.83)**, whereas the manuscript reports 2.17 (0.53 to 3.81) on 26 countries. On the same sample, *total community J01* → CRKP is **8.22 (5.98 to 10.47)**. Community J01 → MRSA is −2.44 (−3.45 to −1.43), and hospital J01 → MRSA is −0.51 (−1.45 to 0.44).
- **Locked test** (`results/metrics.json`): M3, the fixed-effects model without consumption, had MAE 4.39 pp for MRSA, against M5 4.92 and M2 1.78. For CRKP, M5 (4.52) and M6 (4.42) were *better* than M3 (4.91). M4, which uses lagged consumption, had MAE 3.31 for CRKP, lower than every consumption-free baseline (best: M0 3.56).
- **Required-reduction bootstrap** (`results/runs/scenario/*/seed_0/metrics.json`): 499 replicates (`n_boot // 4`, seed 20261203), not 1 999. The stored median and CI ("required_median_pct" 60.5 for MRSA) come from about 3 reachable replicates.
- **Primary sample:** 20 countries. AT, CY, CZ, DE, ES, IS, PL, RO, SK and the UK are absent (LI is excluded by design). 13 of the 20 MRSA series start in 2005.

## Issues

### MAJOR

**1. The sign of the primary association depends on the estimator, which points to co-trending (spurious regression), not year-to-year co-movement.**
- With country and year effects, β_cum from levels of log consumption on levels of logit(p) is identified mainly by differences between countries in *long-run trends* of both series. Both series are highly persistent: ESAC consumption is near I(1), and MRSA declined steadily.
- The authors' own country-trend model removes the MRSA estimate (−0.16; Table S1), and my first-difference estimate reverses its sign (+0.48, SE 0.49). Without isolate weights the estimate is −1.17 (p ≈ 0.11).
- So the abstract's "higher total consumption was associated with lower … resistance" reflects one estimator's weighting of low-frequency variation. The Discussion's text (Section 4, para 1) that the result was "robust to income adjustment, placebo tests and the exclusion of any one country" is selective.
- **Fix:**
  - Report the first-difference (or Δ-on-Δ distributed-lag) and country-trend estimates as pre-specified-equivalent co-primary sensitivities, each with cluster bootstrap CIs, in Table 2 and in the abstract.
  - Rephrase RQ1's answer as "no robust within-country association in either direction".
  - Add panel unit-root and cointegration diagnostics (or at least the within-country autocorrelation of x and logit p) to justify a levels specification.

**2. The scenario verdicts follow mechanically from the sign of β_cum and extrapolate a coefficient the authors themselves call confounded.**
- With β_cum < 0, any consumption cut raises predicted p, so "incoherent" and "no reduction reaches the target in 99%" are restatements of the sign test. They are not independent evidence.
- The +31.2% and +16.0% "implied changes in incidence" sit in the abstract as quantities, while Section 4 says the coefficient "most likely reflect[s] confounding". Under the country-trend specification the MRSA implied change is +1.4% (my computation), so the verdict is not robust to issue 1.
- The verdict compares a consumption-only effect, with year effects frozen at 2019, against a total target. That is legitimate only as a "via consumption alone" counterfactual, and it should be labelled that way throughout.
- **Fix:**
  - State explicitly in Section 2.6 that, under this model, the verdict is "incoherent" whenever the bootstrap interval of β_cum excludes positive values large enough to reach the target, and give that threshold β (the β_cum needed to deliver −15%, −10% and −5%).
  - Report the threshold β alongside the estimated β_cum interval. This is the transparent version of RQ4.
  - Re-run the scenario under the country-trend and first-difference models, with bootstrap.
  - Remove the +31.2% and +16.0% point figures from the abstract, or pair them with the trend-model figures.

**3. The class-matched result in the abstract and conclusions is post hoc, rests on a non-comparable sample, and is not supported on the common sample.**
- The class analyses were implemented after the primary results were seen (Deviations, 2026-12-01). They use CR1 z intervals rather than the declared-primary bootstrap, a different sample (26–27 countries, class series 2009–2022, versus 20), and no multiplicity control across the 5 class-matched plus 3 exploratory fits.
- On the primary country-years, J01D → CRKP is 2.13 (−0.58 to 4.83). Total community J01 → CRKP is 8.22 (5.98 to 10.47) on the same sample. This contradicts Section 4, para 3 ("total consumption … did not") and the policy recommendation in para 4 that class-specific stewardship "is the consumption lever with empirical support in our data".
- The J01DH analysis for *Acinetobacter* uses 7 clusters, where CR1 is not usable.
- **Fix:**
  - Remove the class-matched sentence from the abstract results and conclusions, or label it exploratory with its bootstrap CI.
  - Run total versus class exposures on an identical country-year sample.
  - Report bootstrap intervals and a multiplicity statement (number of class and exploratory fits; Holm or FDR).
  - Do not report CR1 intervals for fewer than ~10 clusters.

**4. The forecast-comparison claims are mis-stated and the comparison is not structural.**
- The abstract says "Models including consumption forecast 2020–2024 resistance less accurately than persistence or exponential smoothing". But M4, which includes lagged consumption, beat all consumption-free models for CRKP (3.31 vs 3.56).
- Most of the deficit of M5 and M6 is shared with M3, the same fixed-effects model without consumption (MRSA: M3 4.39, M5 4.92, M2 1.78). The deficit therefore comes from year-effect extrapolation, not from consumption.
- The clean test of RQ3 ("does adding consumption improve forecasts?") is M5/M6 versus M3. That comparison favours consumption for CRKP.
- The paired comparison picks the best of four baselines and the best of two proposed models by test-set MAE (`scripts/collect_results.py` lines 116–117). The bootstrap CI does not reflect that selection.
- The 2020–2021 consumption fall coincided with COVID-19 changes in case mix and blood culturing, so calling it "a direct test" (Section 3.4) overstates it.
- **Fix:**
  - Add the M5−M3 and M6−M3 (and M4 versus M4-without-consumption) paired differences with country bootstrap CIs as the primary RQ3 contrast.
  - Re-word the abstract to "fixed-effects models with consumption", and acknowledge the M4 CRKP result.
  - Either fix the comparator in advance (as the pre-registration's wording implies: "best consumption-free model (M0–M3)", chosen on the inner validation) or bootstrap the whole selection.
  - Add a COVID caveat.

### MODERATE

**5. Small-cluster inference is inconsistent with the stated primary method.**
- Section 2.4 says the bootstrap interval is primary, but the Holm p-values are CR1 Wald with a normal reference (`association.py` line 24; `collect_results.py` line 56).
- The asymmetric β+/β−, class-matched, GLASS-comparator and sensitivity intervals are all CR1 z intervals. With 20 clusters (and 7–8 for CRACI and J01DH), z references are anti-conservative.
- The pairs cluster bootstrap with fixed effects and duplicated clusters is implemented correctly (relabelling, `association.py` line 58). For CRKP it gives a highly asymmetric interval (−6.55 to 9.90 vs CR1 −0.70 to 7.24), and the leave-one-out range is −1.72 to 8.79, so a single country is influential. Percentile intervals are unreliable in that setting.
- **Fix:**
  - Use t(G−1) references, or CR2/CR3 with Bell–McCaffrey degrees of freedom, for every CR1 result.
  - Derive the Holm p-values from the bootstrap (or a wild score bootstrap, Kline and Santos 2012) to match the declared primary method.
  - Report n_ok for each bootstrap.
  - Name the influential country for CRKP and show results without it.

**6. Quasi-binomial weighting by isolates is mis-specified given the overdispersion structure.**
- The scale is 4–6 with N in the thousands. Quasi-binomial variance is proportional to N, which assumes extra-binomial variation shrinks with N. Between-year logit noise does not.
- As a result, FR, SE and IT carry 41–42% of isolate weight, and the estimates are effectively driven by a few large surveillance systems. The unweighted estimate attenuates MRSA to −1.17 (p ≈ 0.11).
- **Fix:** Fit one of the following and report it as a sensitivity:
  - a beta-binomial, or a logit-normal GLMM with an observation-level random effect;
  - empirical-logit WLS with weights 1/(1/(Np(1−p)) + τ²).
- Also report country-level influence or isolate shares.

**7. Some deviations from the pre-registration are undisclosed, and some documentation contradicts the code.**
- **Undisclosed or unmentioned deviations:**
  - Scenario sensitivity weights changed from *population* (prereg Analysis E) to *equal* (`run_all.py` line 138, variable still named `eu_pop`).
  - The required-reduction bootstrap uses 499 replicates with seed 20261203, not 1 999.
  - These pre-registered analyses are absent: "excluding countries with total-care-only or reimbursement-only consumption data", the *K. pneumoniae* carbapenem analysis excluding 2019 onwards, and the S3 full-period (2005–2024) scenario refit.
  - The GLASS–EU β_cum difference "with 95% CI" (Analysis D) is not reported. Section 3.7 says only "unlike".
- **Documentation that contradicts the code or data:**
  - The Deviations entry claims "exposure series start 2008–2010 … development period roughly 2010–2019". In fact 13/20 MRSA series start in 2005, and `esac_exposure_machine.csv` has total J01 from 1997 for many countries.
  - `forecast.py` docstring says "empirical quantiles", but the code uses normal × SD.
- **Fix:** Run the missing analyses or list them in Section 2.9 with reasons, correct the Deviations text, and report the GLASS–EU difference with its CI.

**8. Sample selection and the "EU-level" claim.**
- Ten EU/EEA countries, including DE, ES, PL, RO, AT and the UK, do not enter the primary sample. The manuscript neither names them nor gives a reason for each (data-availability rules: machine-readable sources only, latest contiguous run, 8 development years).
- The "EU-level" scenario is therefore a 20-country, isolate-weighted average. Missingness here is unlikely to be random: these are large, often high-resistance countries.
- Sensitivity analyses also change the sample (lags01: 22 countries; lags04: 17; community: 23; class: 26–27), so differences between Table S1 rows mix specification with sample.
- **Fix:**
  - Add a country inclusion table with exclusion reasons.
  - Rename "EU-level" to "20-country".
  - Re-run every sensitivity on the common primary sample (alongside the maximal sample).

**9. Identification and interpretation of the asymmetric partial-sum model.**
- xpos (non-decreasing) and xneg (non-increasing) are cumulative series anchored at each country's first consumption year. Within country they behave almost like deterministic trends.
- Two consequences follow. β− is identified mainly by countries with secular declines in consumption, confounded with secular declines in MRSA (issue 1). And β+ and β− at three lags each are highly collinear.
- Interpreting β− as "years after falls in consumption had higher, not lower, resistance" (Section 3.3) is not warranted. Scenario S2 extrapolates β− to falls of 20%, larger than most observed falls.
- **Fix:**
  - Report the within-country correlation and VIF of the xpos and xneg terms.
  - Fit a first-difference asymmetric model (Δ+ and Δ− at lags 0–2).
  - Present S2 as a descriptive sensitivity only.

**10. The placebo-lead and permutation tests are over-interpreted.**
- The MRSA lead coefficient is −0.52 (−1.78 to 0.74). The interval includes values of the same order as β_cum, so "future consumption did not predict current resistance" is absence of evidence.
- For development rows from 2018–2019, the leads take 2020–2021 COVID-era consumption.
- The permutation test reassigns whole trending series, so it tests the specific pairing but not the co-trending artefact in issue 1.
- **Fix:**
  - Report an equivalence-style statement (e.g. whether |lead| < |β_cum| / 2 can be excluded).
  - Restrict leads to consumption up to 2019.
  - Add a permutation of first-differenced series.

### MINOR

**11. Prediction intervals.**
- The intervals are Gaussian on the logit scale, using the SD of inner-validation errors (4 origins × horizons 1–3). Horizons 4–5 are inflated by √(h/3), and bias is excluded because `std()` centres the errors.
- This explains why consumption models cover only 0.61–0.65 at the 80% level for MRSA, compared with 0.85–0.90 for persistence and smoothing.
- **Fix:** Describe the rule exactly, use empirical quantiles that include bias (or split-conformal intervals), and report the inner sample sizes per horizon.

**12. Required-reduction summaries.**
- The median and 95% CI of r* are computed over the reachable replicates only (about 3 of 499 for MRSA and 4 of 499 for 3GCREC) and stored in `metrics.json`.
- **Fix:** Never report them. Report the share unreachable with its replicate count (499) and the grid limit (−95%).

**13. Scenario construction details.**
- Only the 2028–2030 path values enter lags 0–2, so the "linear path" is effectively a step change of −18% to −20%. Say so.
- The limitation that projections "understate its effect" if consumption lowers total BSI incidence asserts a direction without evidence. State it as an untested assumption with unknown direction.
- **Fix:** Make both changes in the text.

**14. Interpretation of GLASS and causal or policy language.**
- Section 3.7 says 3GC-R *E. coli* "moved with consumption". The bootstrap lower bound is 0.02, there are 2 unadjusted tests, and the model is a fractional logit with pseudo-denominator 100 and equal country weights. That is an over-claim.
- The GLASS holdout comparison quotes M1 (6.0) as the comparator, although M3 had 5.86.
- Section 4, para 4 makes policy prescriptions ("should continue to use simple extrapolation"; "the consumption lever with empirical support") that the analyses cannot carry.
- **Fix:** Soften these statements to associational language and use the best GLASS baseline.

## Why the number of issues is reasonable
I list 4 MAJOR and 6 MODERATE issues. I found no fatal flaw: the data handling, test lock, and core GLM and bootstrap code are correct, and I reproduced the primary numbers exactly. The problems lie in robustness and interpretation, not in errors of computation.

## Scores (1–10)
- Novelty: 6
- Rigour: 4
- Statistics: 4
- Reproducibility: 8
- Clarity: 7
- Journal fit: 7

## Recommendation
**Major revision.** The headline conclusion is that consumption cuts give no basis for expecting the MRSA and 3GC-R *E. coli* targets to be met. That may survive, but only as "no robust within-country association". The current framing ("lower, not higher", "+31% implied increase", "class-specific stewardship has empirical support") is not supported once estimator choice, weighting and a common sample are taken into account.
