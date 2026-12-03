# Review R18 (Round C2) - Competing researcher

## Summary
The paper links EARS-Net resistance proportions with ESAC-Net total J01 consumption for 20 EU/EEA countries (2005-2019), estimates within-country associations with an isolate-weighted binomial two-way fixed-effects model, and derives the coefficient beta* a 20% consumption cut would need to deliver each 2030 resistance target. It concludes that associations for MRSA and 3GC-R E. coli are negative or unstable and that no specification supports beta*, that carbapenem-resistant K. pneumoniae is compatible with a contribution, and that consumption does not improve forecasts of 2020-2024. A rival analyst can attribute much of this to estimator, weighting, window, sample and forecasting-design choices; I ran the checks below with the repository code (OMP_NUM_THREADS=1) and no repository file other than this review and the CSV was changed.

## Already covered by the authors (not demanded again)
Multiverse over four estimators, lags 0-1/0-2, total/community/hospital/class exposure (results/multiverse_specs.csv, 208 specs); leave-one-out; drop top-3 weight countries; drop total-care/reimbursement countries; Cyprus re-inclusion; lags 0-4; country trends; common-trend model; GDP; placebo leads; permutation; equal-weight/immediate-cut/population-weight beta*; long differences.

## Issues (full detail in issues_R18.csv)
1. MAJOR - The "levels rule out, differences cannot" contrast is a weighting artefact: the fd estimator is unweighted OLS on empirical logits. Inverse-variance-weighted first differences give MRSA -0.80 (-1.45,-0.14) and 3GC-R E. coli -0.69 (-1.37,-0.02), both excluding beta*.
2. MAJOR - Estimation weights (isolates: FR 21%, SE 12%) differ from beta* weights (Italy 51% for MRSA); effective clusters about 10-11, not 20; the pre-registered wild bootstrap was dropped. Demand target-weighted and random-slope estimates and an effective-cluster reference.
3. MAJOR - The negative sign comes from isolate weights and 2005-2011: unweighted MRSA is -0.16 (2010+) and +0.02 (2014+); only 2 of 4 unweighted MRSA total-J01 specifications exclude beta*. The multiverse has no window or weight-scheme dimension.
4. MAJOR - Sample composition flips the MRSA sign (community J01: -2.23 with G=18 vs +0.42 with G=23); country, year and exposure effects are not decomposed; the 10 excluded countries include the largest.
5. MAJOR - CRKP "compatible" is a Greece-Italy result (90.4% of resistant isolates; 9 of 20 countries never above 2%; drop EL gives 8.79, drop IT gives -1.72; informative G about 11).
6. MODERATE - Forecast test applies a deviation-identified coefficient to raw consumption including the common pandemic fall; with year-demeaned exposure the MRSA penalty halves (+0.15 to +0.21), 3GC-R becomes mixed (-0.07 to +0.34), CRKP gain grows (-1.05 to -0.97). "Best of four baselines" is chosen on test MAE.
7. MODERATE - beta* construction: lag-window evaluation of a linear path, one logit coefficient for all baselines, whole target attributed to consumption, verdict judged against the primary (largest) beta* only.
8. MODERATE - ESAC splices (community+hospital sum before 2012, AER-2021 2012-2018, AER-2025 from 2019) with country-specific steps (BG +4.8 to +6.1%, LT -5.8%, SI -6.9%, PT -3.9%); 40% of rows are pre-2012. Demand single-vintage and splice-indicator checks (my 2012+ check suggests the sign is not splice-driven).
9. MODERATE - No control for testing intensity/coverage although it is named as the likely source of negative bias; no resistant- versus susceptible-count test of the "total BSI incidence unaffected" assumption.
10. MODERATE - Two-year distributed lag, AR 0.55 and trending series versus an 11-year target; no error-correction/long-run estimator; lags 0-4 change the sample.
11. MODERATE - Class models are one-at-a-time, community-only, to 2022; no joint model or class-specific beta*; Sec 4 over-reads imprecise class estimates.
12. MINOR - "x of 20 specifications" tallies treat non-independent, author-composed specifications as votes.
13. MINOR - Reverse causation (consumption responding to resistance) is untested; the placebo-lead interval is too wide.

## Scores (1-10)
Novelty 6; Rigour 5; Statistics 4; Reproducibility 7; Clarity 6; Journal fit 7.

## Recommendation
Major revision. Disclosure is unusually candid and the question is useful, but the headline verdicts (levels exclude, differences cannot, CRKP compatible) depend on weights, window, sample and two countries, and need the control analyses listed above before they can be stated.
