# Review R16 (round C2): statistician / epidemiologist

## Summary
The paper links EARS-Net resistant-isolate counts to ESAC-Net total J01 consumption in 20 EU/EEA countries (development years 2005–2019). It estimates within-country distributed-lag associations with a two-way fixed-effects quasi-binomial GLM, which come out negative for MRSA and 3GC-R *E. coli* and imprecise but positive for carbapenem-resistant *K. pneumoniae* (CRKP). It then compares those estimates, and a post hoc multiverse of 20 total-consumption specifications, with a post hoc "required coefficient" β\* derived from the 2030 targets. It concludes that the data give no evidence that the 20% consumption cut would deliver the MRSA/3GC-R *E. coli* targets, that the conventional estimator rules this out, and that the CRKP data are "compatible with a contribution".

## What I checked myself (OMP_NUM_THREADS=1, scratch scripts only)
- I re-fitted the primary model and checked that the linearised IRLS form reproduces β_cum and its CR1 SE (MRSA −1.971/0.530; 3GCREC −0.991/0.358; CRKP 3.270/2.024).
- **Wild cluster restricted bootstrap** (Webb 6-point weights, 1 999 draws, on the IRLS-linearised model with the β_cum restriction imposed):
  - MRSA: p = 0.003 for H0 β_cum = 0 and p = 0.001 for H0 β_cum = β\* = 1.09.
  - 3GC-R *E. coli*: p = 0.0065 (H0 = 0) and 0.0015 (H0 = β\*).
  - CRKP: p = 0.187 (H0 = 0).
  - So the MRSA/3GCREC primary inferences survive a few-cluster-robust method. This is to the authors' credit, and I do not raise the 20-cluster issue against those two primary estimates.
- **Information weights.** I computed each country's share of N·p̂(1−p̂), i.e. its share of the information in the weighted GLM:

  | Combination | Largest shares | Effective G (1/HHI) |
  |---|---|---|
  | MRSA | FR 27%, IT 18%, PT 15% | 6.8 |
  | 3GCREC | IT 22%, FR 17% | 9.3 |
  | CRKP | IT 46%, EL 39%, PT 9% | **2.7** |

- **CRKP influence checks:**
  - Without IT: β_cum = −1.72 (−8.63 to 5.19).
  - Without EL: 8.79.
  - Within the "excluding total-care countries" sample (reported as 8.11, 4.96 to 11.25): IT holds 77% of the information (effective G = 1.6), and dropping IT gives −1.09 (−6.95 to 4.77).
- **Raw EARS-Net N for Greece and Italy (ears via run_all.load_data):**
  - Greece 2018 → 2019: MRSA 888 → 170, 3GCREC 1 640 → 190, CRKP 1 498 → 312. This is a 2019 reporting collapse.
  - Italy: tested isolates doubled between 2017 and 2018 (MRSA 3 591 → 8 263).
- Verdict tables: I read results/multiverse_specs.csv and the metrics.json of runs a2, a2b, a3, a4, a5 and a6.

## Issues

1. **(MAJOR) The "excluded/ruled out" verdict treats a non-causal, specification-unstable estimator as if it estimated the policy dose–response.**
   - β\* is a causal quantity: the effect of an EU-wide sustained cut. The verdict "not supported = upper bound < β\*" is valid only if the estimator is unbiased for that quantity.
   - The paper's own evidence says it is not:
     - Weighted two-way FE gives −1.97. Adding country trends gives −0.16. First differences give +0.36 (multiverse rows 4, 6, 7).
     - Under strict exogeneity, FE and FD estimate the same parameter (Wooldridge, ch. 10.7). Their divergence is therefore evidence of feedback, trending confounders or measurement error, not of "estimator choice".
     - The Discussion (l.142) argues that culturing intensity biases β_cum downwards. Downward bias makes it *easier* for the upper bound to fall below β\*. So the claim at l.68 that the exclusion test is conservative ("low power makes it harder, not easier") holds only for an unbiased estimator.
   - The abstract (l.18), §3.3 (l.114) and the Conclusions (l.148) still say "the conventional estimator rules it out".

2. **(MAJOR) The CRKP conclusions rest on two countries, and t(19) inference is invalid there.**
   - The information weights give an effective cluster count of 2.7 (IT 46%, EL 39%). With so few effective clusters, CR1 SEs with a t(19) reference over-reject.
   - The "supported" verdicts and "clearly positive" statements do not survive inspection:
     - "3 of 20 supported" (Table 3; l.114).
     - "excluding total-care countries ... clearly positive (8.11; 4.96 to 11.25) ... entirely above β\*" (l.104, l.114). This is essentially Italy alone (effective G = 1.6). Without IT it is −1.09.
   - Italy enters with only 8 development years (2012–2019), and the paper itself lists it among countries with a consumption-collection change.
   - "Compatible with a contribution" in the abstract and Conclusions is a two-country statement.

3. **(MODERATE) The 2019 baseline weights carry surveillance artefacts.**
   - β\* and the scenario weight countries by 2019 resistant isolates (association.py l.108; robustness.py l.170).
   - Greece's 2019 tested counts fell to 13–19% of their 2018 values. Italy's coverage doubled in 2018.
   - Italy's 2019 weight share is 51% (MRSA), 46% (3GCREC) and 75% (CRKP; run a6). The paper discloses only the MRSA figure (l.68, l.142), not the 75% for CRKP.
   - The weights in the primary model are also N, so Italy's 2018–2019 rows dominate.

4. **(MODERATE) The primary-interval rule was changed without being listed as a deviation.**
   - The protocol (PREREGISTRATION l.69–70) says "the bootstrap CI is primary when they differ".
   - The manuscript makes CR1 t(G−1) primary and the bootstrap a "check" (l.58; Amendment A3.4). This is not listed in §2.10.
   - For CRKP the two intervals differ greatly: t gives −0.97 to 7.51, the bootstrap −6.55 to 9.90.
   - The Figure 2 caption (l.186) says the EU intervals are bootstrap intervals, but make_figures.py l.77 plots the t intervals.
   - The β\* bootstrap uses 499 replicates and a new seed (20261204) rather than the protocol's 1 999 and 20261201.

5. **(MODERATE) Inaccurate reporting of the MRSA verdicts by estimator (l.110, l.132).**
   - "The levels fixed-effects estimators excluded it in all eight specifications" is wrong. There are 12 levels-FE total-consumption specifications. The unweighted two-way FE (fe_uw) includes β\* in 2 of 4 (class_rows: upper bounds 1.68 and 1.44; run a6 by_estimator.MRSA.fe_uw).
   - The 9 "includes" are 4 FD + 3 long-difference + 2 fe_uw, but the text attributes them to difference-based estimators only.
   - The Discussion's "levels fixed-effects models ... did" rule it out is therefore also inaccurate.

6. **(MODERATE) The long-difference comparison uses a different population from β\*.**
   - The long differences (run_all.py l.581–593) need a 2005 or 2010 row, so IT (first year 2012), NL (2012) and PT (2011) drop out: n = 17 for 2010 and 13 for 2005.
   - β\* is 51% Italy-weighted, yet it is applied unchanged.
   - The endpoints are single years, and the 2019 endpoint for Greece is the artefact in issue 3.
   - The paper calls the long differences "closest to the decade-long change" (l.68, l.132).

7. **(MODERATE) Multiverse vote counting is not inference, and the counts are mismatched to β\*.**
   - The 20 specifications are highly dependent, because two samples are nested and lags 0–1 are nested in lags 0–2. Counting how many are excluded, supported or include β\* has no error rate.
   - Each specification is compared with the lags-0–2, primary-sample β\* (run_all.py l.843–848), although:
     - A2.9 computed a class-sample β\* (1.03 MRSA, 0.63 3GCREC, 0.35 CRKP) that was never used.
     - Lags-0–1 specifications imply a different β\*.
   - The CRKP "supported" specifications are fragile:
     - Two are fe_trend on the class-rows sample: SE 0.56–0.79, against about 2.0 elsewhere. This is near-saturated (about 9 years per country plus 20 country trends), and the same estimator on the primary sample gives 0.95 (−1.76 to 3.67).
     - One is unweighted first differences of empirical logits. In 15 of 20 countries these are built from 0–20 resistant isolates per year.

8. **(MODERATE) No precision or power analysis, so the CRKP non-exclusion is uninformative by construction.**
   - With SE 2.02 and β\* = 0.36, the power to detect β\* against 0 is about 5%.
   - Excluding β\* would need β̂ < −3.87. No plausible outcome could have produced a "not supported" verdict.
   - For MRSA, the power to detect β\* against 0 was about 49%.
   - The abstract presents CRKP as "compatible with a contribution". It should say the data are uninformative.

9. **(MODERATE) The pre-registered result is missing from the abstract, and the post hoc reframing is a garden of forking paths.**
   - The protocol's RQ4 verdicts are absent from the abstract: MRSA +31.2% (10.1 to 56.7), "incoherent"; 3GCREC +16.0%, "incoherent"; CRKP "indeterminate" (Table S3).
   - Every headline number is post hoc: β\*, P(β_cum ≥ β\*), the 20-specification counts and the largest-estimate implied change. The reframing was decided after the locked test (l.36).
   - There are six amendments, and the precedence of A1.6, A2.7–A2.9, A4, A5 and A6 cannot be verified.
   - The total number of estimates computed (208 multiverse rows plus about 90 sensitivity rows) is not stated.

10. **(MINOR) P(β_cum ≥ β\*) is presented as a probability (abstract, Table 3).**
    - It is a pairs-bootstrap proportion, not a posterior probability.
    - With an effective G of 2.7 for CRKP, the bootstrap distribution is a mixture driven by how many times IT and EL are drawn: about 12% of replicates contain neither.

11. **(MINOR) β\* assumes an equal spread across lags (robustness.py l.162), but the estimated lag profiles are unequal.** For example, CRKP is 1.08 / 1.84 / 0.35, and lags-0–1 specifications are compared with the lags-0–2 β\*.

12. **(MINOR) "Implied change at largest estimate" is a maximum over 20 estimates, so it suffers from the winner's curse.** For CRKP it gives −55.3%, which is implausible. It is reported without an interval (Table 3).

13. **(MINOR) The weight-influence check drops the wrong countries.** It drops the top three by N (FR, SE, IT). By information weight the top three are FR, IT and PT (59%), and SE contributes little (l.104; run_all.py l.596).

14. **(MINOR) Forecast claim not supported by the interval.** "Improved the fixed-effects model ... for CRKP" (l.124) rests on ranges across extrapolation settings, which carry no sampling uncertainty. The only interval reported includes zero.

15. **(MINOR) The permutation placebo is not exchangeable.** Series with different year spans are reassigned, and rows with missing values are dropped (run_all.py l.236–241). The permuted samples therefore differ in size from the observed sample: MRSA permutation p = 0.019 against t-based p = 0.0014.

16. **(MINOR) Holm p-values are reported against a directional hypothesis.** The Holm-adjusted p = 0.004 (MRSA) and 0.024 are two-sided tests of an effect *opposite* to the pre-registered directional H1. This should be stated, or a one-sided p for H1 reported (about 1).

Disclosure: while checking the CSV header format I inadvertently displayed the first two rows of REVIEW/issues_R13.csv. I did not use them, and none of the issues above comes from them.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 6 |
| Rigour | 4 |
| Statistics | 4 |
| Reproducibility | 8 |
| Clarity | 6 |
| Journal fit | 7 |

## Recommendation
**Major revision.**
- The MRSA and 3GC-R *E. coli* primary associations are robust under a few-cluster-valid bootstrap.
- The verdict logic needs to be rewritten:
  - Drop "rules out".
  - Present the CRKP analysis as an Italy–Greece case study that is uninformative for the target.
- Reweight or validate the β\* baseline, and correct the misreported estimator counts.
