# Review R20 (round C2): final rejector

## Summary
The manuscript links EARS-Net resistant-isolate counts with ESAC-Net total antibiotic consumption in 20 EU/EEA countries (2005–2019) and fits two-way fixed-effects binomial models with distributed lags. The protocol-specified hypothesis (positive within-country association) is not supported: MRSA and 3GC-R *E. coli* estimates are negative and carbapenem-resistant *K. pneumoniae* is imprecise. A post hoc "required coefficient" β\* (the β~cum~ at which a 20% cut alone would deliver each 2030 target) is then compared with the estimates, and the paper concludes that the data "give no support" to the consumption target delivering the MRSA and *E. coli* targets. A held-out forecast test on 2020–2024 finds no predictive gain from consumption.

What I checked: every headline number in the Abstract, Section 3.2–3.3, Tables 2–3 and S1/S3 against `results/metrics.json`. I rebuilt the primary panel with `src/amrtargets/preprocessing/panel.py`. I read the β\* code (`src/amrtargets/statistics/robustness.py` L25–72) and the model code (`src/amrtargets/models/models.py`), and I computed the probability of a "supported" verdict under the paper's own decision rule. The numbers are mostly reproduced correctly. The problem is what they can and cannot show.

## FATAL reason for rejection

**1. The central post hoc test cannot give an informative answer. Its "firm" conclusion is guaranteed by design, and its stronger conclusion rests on an estimate the authors themselves call unreliable (Sections 2.6, 3.3, 4, 5; Table 3).**

- **(a) "Supported" was almost impossible to reach.** A "supported" verdict needs the lower 95% bound to be at least β\*. With the primary SE (0.530 for MRSA, 0.358 for *E. coli*; `a8.mde.*`), that needs an estimate above 2.20 for MRSA and above 1.40 for *E. coli* (`a8.mde.*.supported_if_est_above`). That is about twice β\* (1.09 and 0.65). If the true coefficient were exactly β\*, the chance of a "supported" verdict is 2.5% by construction. At 1.5×β\* it is 15% (MRSA) and 13% (*E. coli*). At 2×β\* it is 49% and 39% (my calculation with t(19) and the reported SEs). The minimum detectable β~cum~ (1.56 MRSA; 1.06 *E. coli*) is at or above β\*. So the conclusion the paper calls firm, "no analysis supported a coefficient as large as β\*" (Section 3.3, final sentence; Discussion paragraph 1; Conclusions), is near-certain whatever the truth. It carries almost no information.
- **(b) The only informative verdict depends on the negative sign, which the authors disown.** "Not supported" (upper bound below β\*) holds only because the estimates are negative. The paper says these negative estimates "should not be read as protective effects" and that they are fragile:
  - unweighted and 2012-start MRSA estimates are near zero;
  - the common-trend model makes *E. coli* positive (0.25; −1.02 to 1.53; not determinable);
  - the specification-curve permutation gives p = 0.39 for MRSA;
  - the 23-country community-consumption set gives "not determinable".
- **(c) The estimand does not match the policy.** With year effects, β~cum~ is identified only from country-specific deviations from the common pattern. An EU-wide 20% cut, which is what the target is, is absorbed by the year effects (the paper says so in Sections 2.4 and 3.5). The one model without year effects reverses the sign for *E. coli*.
- **(d) The framing was chosen after the results were known.** The β\* framing was adopted after the held-out-test results were known (Section 2.1). It replaced the protocol-specified scenario analysis, which was demoted to Table S3. Yet β\* drives the title, abstract and policy message.

Taken together, the headline policy statement ("the consumption target should not be counted on … because there is no empirical support that it will", Discussion paragraph 4) is an absence-of-evidence argument. It comes from a post hoc test that could not have produced evidence of support, applied to an estimand that excludes the policy contrast. That is a conclusion not supported by the evidence, which is grounds for rejection under Frontiers' soundness criterion.

In fairness, one result would partly rescue the paper, and the authors do not use it. The country-specific-trend model is the only estimator powered below β\* for MRSA (MDE 0.85 < 1.09; `a8.mde_by_estimator`). Its interval, −0.95 to 0.64 (`sens.country_trends.MRSA`), excludes β\* without relying on a negative sign; the same holds for *E. coli* (upper bound 0.06 < 0.65). A resubmission built around such properly powered, sign-independent comparisons, with the estimand restated honestly, could be reconsidered. The present manuscript does not make that argument.

## Other weaknesses

2. **MAJOR: Selective reporting of the placebo permutation.** The protocol-specified permutation test (999 permutations, Section 2.8) gives p = 0.019 for MRSA and p = 0.027 for *E. coli* (Table S1 rows 88 and 94; `sens.permutation.*`). The Abstract ("not clearly distinguishable from estimates with consumption series permuted between countries") and Section 3.2 cite only the post hoc specification-curve permutation (p = 0.39 and 0.06; `a8.speccurve_perm.*`). The protocol test says the opposite: the negative primary estimates are clearly distinguishable from permuted series. The abstract sentence misrepresents the pre-specified result.

3. **MAJOR: The *K. pneumoniae* evidence is read differently from the MRSA and *E. coli* evidence.** Several analyses give a "supported" verdict for carbapenem-resistant *K. pneumoniae*, and the main text does not say so:
   - excluding total-care/reimbursement countries: 8.11 (4.96 to 11.25) (Table S3); the main text gives this sensitivity for MRSA only (Section 3.2, paragraph 4);
   - excluding Greece: 8.79 (6.58 to 11.00) (`a7.crkp.excl_EL`, verdict "supported");
   - full-period refit: 5.02 (2.14 to 7.90);
   - 2 unweighted difference specifications;
   - 77% of bootstrap replicates are at or above β\* (Table S3).

   For MRSA and *E. coli*, fragile negative estimates still yield "not supported". For *K. pneumoniae*, a majority-positive pattern is labelled "uninformative", and the Abstract says the estimate "could not be compared with β\*". The policy conclusion ("measures beyond total consumption") ignores this lean.

4. **MAJOR: The estimation weights and the β\* weights refer to different countries.** β\* for MRSA is 51% Italy (`a6.weights.MRSA`). Italy contributes only 8 estimation years (2012–2019) and about 9% of the isolates in the estimation sample. France (21%) and Sweden (12%) dominate the estimate (my rebuild of the primary panel). The comparison β~cum~ vs β\* assumes one homogeneous coefficient across countries, which is never tested. Country-specific or Italy-specific estimates, and a test of heterogeneity, are needed. The weights also use reported resistant isolates, which depend on surveillance coverage, not on resistant-BSI incidence.

5. **MODERATE: The post hoc analyses outweigh the protocol.**
   - There are nine amendments, several committed together with their results (Section 2.1).
   - Reframing the paper around β\* came after the test results were known.
   - The analyses were prompted by AI self-critique.
   - The protocol's own target analysis (Table S3) is "incoherent" for MRSA and *E. coli* and was demoted.

   The title, abstract and conclusions are built on post hoc material. At minimum, the abstract must state that the β\* comparison is post hoc. It does say "after the main results", but not that the choice came after the held-out test.

6. **MODERATE: Inference with few effective clusters.** G\* = 9.6, 10.7 and 4.7. The pairs cluster bootstrap replaced the protocol's wild cluster bootstrap. With G\* = 4.7, pairs-bootstrap percentile intervals are unreliable; the *K. pneumoniae* intervals are wildly asymmetric (−6.55 to 9.90 vs t −0.97 to 7.51). The multiverse verdicts use t(G−1) with G = 20, not G\*, which is anti-conservative. Holm p-values use the t reference while the bootstrap is declared primary (Table 2). A wild cluster restricted bootstrap (as in the protocol), or t with G\*−1 degrees of freedom, should be reported.

7. **MODERATE: The "wider set of 23 countries" is misdescribed.** Section 2.8 says the community set "adds Austria, Germany, Spain, Poland and the United Kingdom" (20 + 5 = 25). The fitted set (`a2b.community.MRSA` countries) has 23 countries because it drops Greece and Lithuania. Greece is a high-resistance country, so dropping it bears on the MRSA "not determinable" result. This must be disclosed.

8. **MODERATE: Missed sign-independent evidence.** As noted under issue 1, the paper writes that the "not supported" verdicts "rest on the negative estimates" (Section 3.3). It does not report that the country-trend model excludes β\* with an interval straddling zero. Either the paper's own framing is wrong, or the trend model needs justification as an estimand. This needs reconciling.

9. **MODERATE: Representativeness.** The analysed countries cover 46% of the population of the 30 reporting countries (`a5.coverage` 0.457) and have lower 2019 resistance than the excluded ones (MRSA 8.6% vs 13.7%; *K. pneumoniae* 1.0% vs 4.6%). The EU-level target cannot be assessed on this set, yet the Conclusions speak of "the targets" generally.

10. **MINOR: The forecast test says little about consumption.** Under tuning, the fixed-effects backbone forecasts poorly (MRSA MAE 4.39 for M3 vs 2.35 for persistence; Table 4). Whether consumption adds value is therefore tested inside a weak model. The nested comparison helps but carries no uncertainty.

11. **MINOR: Inconsistent CI for *K. pneumoniae*.** The upper bound is 9.90 in Section 3.2 and Table 2 but 9.91 in the Abstract and Table 3 (`a7.primary_boot.CRKP.hi` 9.9054; `assoc.CRKP.boot_hi` 9.905).

12. **MINOR: GLASS interval type.** The GLASS *E. coli* interval in Section 3.6 (0.05 to 0.75) and Table 2 is the t interval. The Figure 2 caption and legend say GLASS intervals are country-cluster bootstrap (0.02 to 0.77; `glass.3GCREC.boot_*`). The interval type must be consistent.

13. **MINOR: Outcome vs target metric.** The model uses resistant proportions while the targets are incidence. The assumption that total BSI incidence is unaffected by consumption is acknowledged but not quantified. A bound, for example using MSSA trends, would help.

14. **MINOR: Not submission-ready.** Authors, affiliations, word count, funding, CRediT roles, conflict-of-interest statement, repository DOI, ethics confirmation and AI model names are all placeholders. Frontiers would return the manuscript administratively.

## Scores (1–10)
- Novelty: 5
- Rigour: 4
- Statistics: 4
- Reproducibility: 8
- Clarity: 5
- Journal fit: 7

## Recommendation
**Reject**, for issue 1. The post hoc required-coefficient test, as designed, cannot support the policy conclusion drawn from it. Issues 2–4 are serious independently. A reframed resubmission could be considered if it:
- states the estimand mismatch up front;
- reports the protocol permutation test faithfully;
- treats *K. pneumoniae* even-handedly;
- builds the target comparison on adequately powered, sign-independent evidence (for example the country-trend model or a formal non-inferiority-style margin).
