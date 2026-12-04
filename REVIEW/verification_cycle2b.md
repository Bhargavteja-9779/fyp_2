# Verification cycle 2b (independent verifier, v7)

Checks run: `check_numbers.py` (0 unmatched), pytest (14 passed), git history of amendments, figures 2-4 viewed, metrics a10/a11/a12, tables 3, S1, S3, S5, results/a7_specs.csv.

Amendment order verified: A10 amendment 38ac1af, code bc0f8ca, results 2e07a79; A11 ec1b72c, 1b166bb, 34be4df; A12 7aeffb1, 203a405, 34be4df. Each amendment precedes its code and results. Caveat: the trend model used as the "sign-independent" anchor (A11.1) was already known to give MRSA near zero, so its choice is outcome-aware (it is a protocol sensitivity analysis, but this should be disclosed).

## R20-1 (FATAL): remains open
- (a) Not guaranteed by design: improved. The headline is now "upper bound below beta*" (a real test), "supported" is stated to be demanding (2.5% if beta = beta*), and "firm conclusion"/"inconsistent" is gone. For MRSA this is genuinely informative: inverse-variance weighted first differences (-0.27; -0.76 to 0.23), country-trend model (-0.16; upper 0.64 vs beta* 1.09; MDE 1.12) exclude beta* with estimates near zero.
- (b) Not dependent on the negative sign: fails for 3GC-R E. coli. All 12 estimates in a7_specs are negative (-0.29 to -2.68). Trend model -0.76 (upper 0.06; MDE 1.16 > beta* 0.65, so power to exclude beta* at a true beta of 0 is about 38%); the no-year-effects model gives 0.25 (-1.02 to 1.53), not determinable (Table S3). The abstract calls the trend estimates "close to zero" and Discussion says the conclusion "does not rest on the fragile negative sign"; both are wrong for E. coli. Conclusions say "every estimator except unweighted differences", contradicted by Table S3 (E. coli, no year effects; MRSA, 23-country community).
- Discussion policy sentence ("no empirical support that it will") still uses the guaranteed-by-design framing.
- Estimand limitation: stated in abstract, Discussion, Limitations and Conclusions. Adequate.
- Missing: restrict the sign-independence claim to MRSA; state E. coli rests on negative estimates, trend-model MDE exceeds beta*, and no-year-effects model is non-determinable; reword the Conclusion and policy sentence. Wording fix only; residual severity is MAJOR-to-MODERATE.

## Other open
- R19-1: same E. coli issue; MDE not in abstract.
- R19-2: estimand stated, but policy verdict language remains (Discussion) and the no-year-effects result is not in the headline.
- R13-1: response says the abstract states the GB K. pneumoniae result; it does not.
- R19-7: paired CIs and per-year MAE done (S5, a12 metrics match text); abstract exception and single-origin limitation absent; rolling origins not run.
- R09-17 / R14-10: abstract grew to 337 words and about 23 numbers (was 311/318); asked for at most 12.
- R19-16 / R09-20: 15 sentences over 60 words in Methods (206 and 162 words); sentence-length SD 19.8 (was 17.9); no pre-specified versus post hoc box.
- V2B-1 (new): Sec 2.10 log count is now correct (ten, A12 listed, da1355b). Still stale: Sec 2.1 "nine amendments (A1-A9)" without A10-A12; front matter "Supplementary tables: 4" (S1-S5).

## Closed or accepted (reasons)
R11-7, R11-15, R11-17, R14-3, R17-10, R19-4, R19-5, R19-11, R19-12, R19-13, R19-17, R19-18, R20-2, R20-3, R20-5, R20-7 to R20-13: fix present and matches results/figures. Limitation accepted: R16-15, R19-9, R19-14, R20-4, R20-6 (WCR not available for binomial GLM; country slopes not estimable; stated). Justified: R19-6, R19-8, R19-10. Human: R19-3, R19-15, R20-14.
