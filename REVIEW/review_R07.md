# Review R07 - Role R7: competing researcher (consumption DOES drive resistance within countries)

Control analyses: `/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/r7.py` (run with OMP_NUM_THREADS=1, repository code: `run_all.load_data`, `build_panel`, `A.fe_fit`, `RB.t_inference`; inputs `results/multiverse_specs.csv`).

## Summary (3 sentences)
The paper derives, for a 20% fall in J01 consumption, the coefficient beta* that would be needed to reach the EU 2030 MRSA, 3GC-R E. coli and CRKP targets, and compares it with within-country fixed-effects estimates (20 EU/EEA countries, 2005-2019) and an 80/64/64-specification multiverse. It concludes that for MRSA (beta* 1.09) and 3GC-R E. coli (0.65) "no specification reaches beta*" and that consumption alone is unlikely to meet those targets, while for CRKP the data are compatible with a contribution. I argue the "no specification reaches beta*" claim is a statement about point estimates only, the evidence is weaker than the Abstract/Discussion wording implies, and the strong "contradicted" wording rests on one specification whose inference is not shown to be robust.

## What I ran and what came out

**(a) beta* under alternative scenario construction (lags 0-2 refit; lags 0-4 refit; isolate vs equal country weights; gradual linear path vs immediate sustained -20%).** The primary beta* reproduces (1.092 / 0.653 / 0.355).

| Pair | model | G, n | beta_cum (95% CI t) | beta*, isolate wt, path | isolate, immediate -20% | equal wt, path | equal wt, immediate |
|---|---|---|---|---|---|---|---|
| MRSA | lags 0-2 | 20, 269 | -1.97 (-3.08, -0.86) | 1.092 | 0.983 | 0.921 | 0.829 |
| 3GC-R Ec | lags 0-2 | 20, 269 | -0.99 (-1.74, -0.24) | 0.653 | 0.587 | 0.607 | 0.546 |
| CRKP | lags 0-2 | 20, 251 | 3.27 (-0.97, 7.51) | 0.355 | 0.320 | 0.276 | 0.248 |
| MRSA | lags 0-4 | 17, 236 | -1.85 (-3.57, -0.14) | 1.032 | 0.829 | 1.012 | 0.813 |
| 3GC-R Ec | lags 0-4 | 17, 236 | -1.41 (-2.47, -0.35) | 0.659 | 0.529 | 0.674 | 0.542 |
| CRKP | lags 0-4 | 17, 220 | 3.38 (-4.83, 11.59) | 0.473 | 0.380 | 0.307 | 0.246 |

Reading: beta* is only modestly inflated by the scenario construction. Equal weights lower MRSA beta* by 16% (1.09 to 0.92) and CRKP by 22%; replacing the gradual path by an immediate sustained cut lowers MRSA beta* by about 10%; the two together by about 24% (0.83). Extending to lags 0-4 does not raise the lag-0-4 beta* (1.03 MRSA) and the lag-0-4 estimates remain negative (-1.85, -1.41), with the sample falling to 17 countries. The best-case beta* for MRSA (0.81-0.83) is still above every point estimate in the multiverse (max 0.75) but now close to it (0.75 vs 0.83). For 3GC-R E. coli the lowered beta* (0.53-0.55) is exceeded by 3 multiverse estimates... see (b): 0.58 max estimate exceeds 0.55. So the "none of 64 specifications reaches beta*" statement is not robust to the scenario choice for 3GC-R E. coli (beta* 0.53-0.55 under the immediate-cut or equal-weight versions vs maximum estimate 0.58). I did not find evidence that lags 0-2 or the 2030 horizon inflate beta* materially; I could not run longer lags in the multiverse because the lag-0-4 panel drops 3 countries.

**(b) Multiverse: upper 95% bounds vs beta* (results/multiverse_specs.csv, own t-based bounds as stored).**
- MRSA: 80 specs; point estimates >= beta*: 0; upper bound < beta*: 63/80 = 78.8%; 17 specs (21.2%) have an upper bound at or above 1.09 (i.e. cannot exclude beta*). Max upper bound 2.12. 
- 3GC-R E. coli: 64 specs; estimates >= beta*: 0; upper < beta*: 52/64 = 81.2%; 12 specs (18.8%) cannot exclude 0.65. Max upper bound 1.39.
- CRKP: 64 specs; upper < beta*: 0%; 60/64 (94%) point estimates >= beta*; only 22% of CIs lie wholly above.
- Subgroups: first-difference estimator MRSA 55% (upper<beta*), 3GC-R E. coli 62%; country-trend FE 100% for MRSA but 62% for 3GC-R; class-specific J01D / quinolone / hospital exposures contribute most of the non-excluding specs (e.g. MRSA hospital J01 first difference est 0.75, CI -0.20 to 1.69; 3GC-R J01D community class_rows fe_trend est 0.58, CI 0.09 to 1.07).
- Sensitivity of the share to beta*: with the equal-weight/immediate beta* (MRSA 0.83) the share with upper < beta* falls to about 65%; with a beta* halved (0.55) it is 52%, with 4 point estimates above it.
- Median CI width is 1.5 (MRSA) and 1.3 (3GC-R). The paper therefore shows that the point estimates fall short, but about one specification in five is also uninformative (imprecise) about whether the required effect is present. The Abstract sentence "none of 80 specifications reached the required value" should be accompanied by this share.

**(c) Long-difference estimator (my own code: for each country the change in empirical logit between 2005 or 2010 and 2019 regressed on the change in log J01, HC3 SEs; "nearest" allows start/end within +-2 years; OLS and inverse-variance WLS).**
| Pair | start | G | OLS beta (95% CI) |
|---|---|---|---|
| MRSA | 2005 exact | 13 | -1.44 (-2.79, -0.09) |
| MRSA | 2005 nearest | 15 | -2.00 (-3.86, -0.13) |
| MRSA | 2010 nearest | 20 | -1.46 (-3.79, 0.87) |
| 3GC-R Ec | 2005 exact | 13 | -2.22 (-4.21, -0.22) |
| 3GC-R Ec | 2010 nearest | 20 | -0.20 (-1.35, 0.95) |
| CRKP | 2005 exact | 8 | 4.06 (-0.02, 8.14) |
| CRKP | 2010 nearest | 20 | 3.86 (-2.68, 10.41) |
Long differences reproduce the sign pattern of the primary model (negative MRSA, negative or null 3GC-R E. coli, large positive but imprecise CRKP); none reaches beta* for MRSA/3GC-R (largest upper bound 1.20, 2010 exact OLS MRSA; 0.95-1.21 for 3GC-R with 2010 start, which includes 0.65) . In 4 of 16 MRSA/3GC-R long-difference variants the upper bound is at or above beta* (MRSA 2005 exact WLS 1.26, MRSA 2010 exact OLS 1.20 and WLS 1.65; 3GC-R 2010 exact WLS 0.97/nearest WLS 1.21, 2010 nearest OLS 0.95), i.e. these cannot exclude beta*. The long-difference does NOT rescue the competing hypothesis: it does not give positive MRSA/3GC-R estimates, but it confirms low power (13-20 countries, SD of the log-consumption change 0.14-0.18, i.e. the observed change is about +-15%, so a -20% scenario is at the edge of the sample support).

## Numbered issues
1. **MAJOR - "No specification reaches beta*" is about point estimates, not evidence of absence.** 21% (MRSA) and 19% (3GC-R E. coli) of multiverse specifications have upper bounds at or above beta*; they are uninformative. Table 3 reports "Share of estimates >= beta*" and "Share of CIs entirely >= beta*" but not the share of CIs entirely below beta* (the quantity that supports "contradicted"). Abstract, Section 3.3 and Section 4 (line "no specification among 80 and 64 produced an estimate that large") must report 79% / 81% and the 17 / 12 specifications that do not exclude beta*.
2. **MAJOR - The "contradicted" verdict rests on a single specification whose sign is acknowledged to be unstable.** The primary CI (-3.08 to -0.86) excludes beta* only because the primary estimate is strongly negative; the paper itself shows the sign is specification dependent (39% / 19% positive). A decision rule that uses the primary model while the multiverse is the central robustness argument is inconsistent; define a multiverse-level (e.g. median, or inference over the specification curve) verdict.
3. **MAJOR - Power / equivalence.** With G = 20, a 15-year window and within-country log-consumption SD of 0.14-0.18, no equivalence or minimum detectable effect is reported. Median CI width is 1.5 (MRSA) and 1.3 (3GC-R); the paper does not state what effect the data could have detected. Provide an MDE/power calculation or an equivalence (TOST-style) test against +-beta*.
4. **MODERATE - beta* is sensitive to weighting and scenario shape.** Equal country weights lower MRSA beta* to 0.92 and CRKP to 0.28; an immediate sustained cut gives 0.83 (MRSA), 0.55 (3GC-R). Under these, the maximum multiverse estimate (0.75 MRSA, 0.58 3GC-R) is within 10% of beta* and for 3GC-R exceeds it. Table 3 and Section 2.6 present one beta* with no sensitivity range. The authors state equal weights as a sensitivity in `config/scenario.yaml` ("sensitivity: equal") but no results are shown in the manuscript.
5. **MODERATE - Lags 0-2 only; lags 0-4 listed as sensitivity but not carried into beta*/multiverse.** Section 2.8 names lags 0-4, but multiverse lags are only 0-1 and 0-2, and the 0-4 model loses 3 countries (17 vs 20). beta* for lags 0-4 is not reported. Reviewers who believe resistance responds over 5-10 years cannot be answered by 2005-2019 data with within-country variation of this size; the paper should state that distributed-lag horizon is limited by design and that long-run effects are not tested.
6. **MODERATE - Total J01 dilutes the relevant exposure.** For MRSA, class-specific quinolone (0.52; 0.00 to 1.04) and other beta-lactam (0.35) exposures are positive; for 3GC-R E. coli J01D community fe_trend reaches 0.58 (CI 0.09 to 1.07), above beta*(equal-weight, 0.61 vs 0.58 near). The target specifies total J01 so the comparison is valid, but "consumption alone" in the title and Conclusions generalises to class-targeted stewardship, which the data do not test (class series 2009-2022 only, coarse classes). Rephrase.
7. **MODERATE - The beta* comparison mixes samples.** beta* is derived on the primary sample (G = 20, n = 269) but 53% of multiverse specifications use the class_rows sample (up to 27 countries) or other exposures (community, hospital) for which the "20% cut in J01 total" is not the same intervention; beta* for those exposures should be recomputed per sample/exposure.
8. **MODERATE - Table/text inconsistency in inference.** Table 2 reports MRSA -1.97 (-3.01 to -0.93) and 3GC-R E. coli -0.99 (-1.69 to -0.29) with z-based cluster CIs, whereas Section 3.2/3.3 and Table 3 use t(19) CIs (-3.08 to -0.86; -1.74 to -0.24) and CRKP (-0.70 to 7.24) vs (-0.97 to 7.51). Using two interval types for the same estimate invites confusion; one should be used throughout and the verdicts stated for both.
9. **MODERATE - Extrapolation beyond sample support.** The within-country SD of ln J01 change over 2005-2019 is about 0.14-0.18 (long-difference samples), while the target scenario is a -20% (-0.22 log) cut. The paper reports the estimate as a log-log "elasticity" and lets beta* = 1.09 stand as a quantity the data could be asked to deliver without discussing that this is at or outside the range of observed within-country changes, and over a different period (2019-2030) with different drivers.
10. **MINOR - Long difference not reported.** The paper (Section 2.8) contains first differences (1-year) only; slow-moving resistance is better captured by long differences (see my table). They give the same sign pattern but weaker precision and should be added as a robustness row (Table S1) to answer the "annual noise attenuates the relationship" objection.
11. **MINOR - Baseline trend not part of beta*.** beta* contrasts S1 and S0 at the 2019 year effect, ignoring that the targets are relative to 2019 incidence; for rising 3GC-R E. coli the target implies a larger required effect than beta* (favours the authors, but should be stated).

## Demands on the authors
(a) Add to Table 3 and the Abstract the share of specifications whose upper bound is below beta* (79% MRSA, 81% 3GC-R), the number that are not informative (17, 12), and weaken "none reached" accordingly. (b) Report beta* under equal weights, immediate sustained cut and lags 0-4 (ranges 0.83-1.09 MRSA, 0.53-0.67 3GC-R) and show that the conclusion survives the lowest value. (c) Provide a minimum detectable effect or equivalence test. (d) Add long-difference estimates (2005/2010 to 2019) to the sensitivity table. (e) Define the verdict at multiverse level and recompute beta* per exposure/sample. (f) Reconcile Table 2 (z-based) and text/Table 3 (t-based) intervals. (g) Moderate the title and Conclusions ("consumption alone") to total-J01 and the 2005-2019 window.

## Scores (1-10)
Novelty 6; Rigour 5; Statistics 4; Reproducibility 7; Clarity 7; Journal fit 8.

## Recommendation
Major revision.

## Notes on honesty
My attempt to show beta* is inflated largely failed: lags and the 2030 horizon change it little, and weights/immediate cut change it by 10-25%; the estimates for MRSA remain below the lowest beta* I computed (0.75 vs 0.83). The competing hypothesis (positive within-country effect of the required size) is not supported by the long-difference or multiverse; the defensible criticism is imprecision and overstatement of "contradicted/none reached".
