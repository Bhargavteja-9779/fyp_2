# Review R25 (round C3): data and generalisation

## Summary
The paper links EARS-Net resistance counts to ESAC-Net total consumption for 20 EU/EEA countries (2005-2019) in a country- and year-fixed-effects binomial model. It derives the coefficient (beta*) a 20% consumption cut would need to meet the MRSA, 3GC-R E. coli and CRKP targets and concludes that MRSA associations are well below it, E. coli associations give no support, and CRKP is inconclusive. Forecasts of 2020-2024 and a non-EU GLASS comparison are offered as validation.

## Issues (details in issues_R25.csv)
1. MAJOR: the MRSA verdict depends on isolate weighting. My re-fit of the country-trend model (same build_panel, DL_TERMS) gives -0.16 (upper 0.63) weighted, but +0.41 (t upper 1.38) unweighted, above beta* 1.09; excluding FR and SE, +0.44.
2. MAJOR: 10 of 30 countries excluded by total-care reporting, with higher MRSA (13.7% vs 8.6%); the 23-country set is not determinable and Spain alone moves it to 0.07.
3. MODERATE: spliced exposure (AER 2019 sector sums, 2021, 2025) with no overlap in the modelled series; residual SD of log consumption is 0.06, comparable to the 6.2% maximum vintage difference.
4. MODERATE: unbalanced panel (IT, NL 8 years; PT 9); balanced 2010-2019 subset gives -1.12 (-2.89 to 0.66).
5. MODERATE: GLASS cannot corroborate: MRSA CI (-1.36 to 1.22) contains beta*, EU-GLASS difference (-0.32 to 3.13) contains zero; Table 2 prints t intervals while the text and header say bootstrap.
6. MODERATE: COVID 2019-2022 changes not used as a direct out-of-sample test of beta.
7. MODERATE: testing-intensity adjustment assumes full national coverage that the data do not give.
8. MINOR: breakpoint/oxacillin-cefoxitin transitions behave like country trends.
9. MINOR: stale data documentation.

Quoted fixes in the CSV. I found no FATAL problem; leakage checks are sound by construction but trivial. Fewer than the usual number of issues concerning duplicates: deduplication is network-level and cannot be tested, so no further action is possible beyond acknowledgement.

## New analysis specified (to break the central claim)
Country-linear-trend binomial model with year effects, lags 0-2 on log total J01, run (a) isolate-weighted, (b) equal-weighted, (c) population-weighted; each on all 20 countries and excluding FR, SE, IT; intervals by country-cluster bootstrap and t(G*-1); verdict against beta* (1.09, recomputed per sample) and the model's MDE. Feasibility run: (b) gave +0.41 with upper 1.38 > beta*. A second analysis: 2019-2022 long difference of logit MRSA on ln consumption, net of EU-wide means.

## Scores (1-10)
Novelty 6; rigour 5; statistics 5; reproducibility 7; clarity 6; journal fit 7.

## Recommendation
Major revision.
