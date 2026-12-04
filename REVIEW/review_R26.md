# Review R26 (round C3): competing researcher

## Summary
The paper fits a country- and year-fixed-effects binomial panel of EARS-Net resistance on ESAC-Net total consumption in 20 EU/EEA countries (2005-2019), finds negative within-country coefficients for MRSA and 3GC-R E. coli, derives post hoc the coefficient beta* a 20% cut would need, and concludes the data neither support nor reliably exclude it. The three supports for that hedged conclusion are weighting dependence, small identifying variation (SD 6%), and a positive 2019-2022 pandemic cross-country regression. K. pneumoniae is called uninformative.

I checked results/metrics.json, a7_specs.csv, a13_specs.csv, multiverse_specs.csv, run_all.py (exp_a13, exp_a14) and the test-access log first, and reran the pandemic design myself. The manuscript is candid and most reported numbers match files. My argument as a competing researcher is that two of the three legs of the conclusion come from analysis choices that are untested.

## Numbered issues (details in issues_R26.csv)
1. MAJOR. The pandemic regression (20 observations) is not robust: unweighted 0.29 (MRSA) and 0.46 (E. coli); matched windows 0.75 and 0.66; excluding Italy 0.59 for E. coli (below beta*); the same design on pre-pandemic windows is negative (-0.68, -3.47, -1.72 for MRSA). The interval includes zero. Needs the stacked-period interaction, window and weighting table, covariates.
2. MAJOR. No simulation shows that the estimators would recover beta = beta*; 'excluded' may be bias. Demand a calibrated simulation with the real consumption series, AR(1) 0.55, country trends and lag spread.
3. MAJOR. 'Depends on weighting' is not tested; shifts (about 0.5) are below SEs; unweighted is inefficient; CRKP variance-component weights equal isolate weights (tau2 = 0), so the 'x of 8' tally has three distinct weightings there.
4. MAJOR. The abstract's headline -1.97 is the most negative of 16 total-consumption specifications (range -1.97 to +0.51, median about -0.46, specification-curve p 0.39).
5. MODERATE. Country selection (20 of 30) drives the verdict; Spain alone moves MRSA to 0.07.
6. MODERATE. The 0.98 reliability ratio measures report-vintage revisions, not exposure error, and cannot change any verdict.
7. MODERATE. Frequency mixing: the 6% annual deviations are not separated from slow components; long-difference intervals include beta*.
8. MODERATE. CRKP intervals rest on a pairs bootstrap with G* = 4.7; linear estimators permit wild restricted bootstrap.
9. MODERATE. Verdicts do not quantify what share of the target is excluded.
10. MINOR. Robustness checks run only on the most negative specification.
11. MINOR. Author placeholders (known human item).

I raised 9 MAJOR+MODERATE issues. Biosafety: no sequence-level requests.

## Scores (1-10)
Novelty 6; Rigour 5; Statistics 4; Reproducibility 8; Clarity 6; Journal fit 7.

## Recommendation
Major revision.
