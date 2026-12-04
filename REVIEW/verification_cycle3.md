# Verification, cycle 3 (R22-R29 and remaining earlier open items)

Evidence checked: manuscript v10 (rendered and source), results/metrics.json (a13, a14, a15, mv_total_summary), results/a13_specs.csv,
test_access_log_notes.md (12 entries), tables Table 2, 3, S3-S6, figures, DATA_LICENCE.md, checklist. pytest: 14 passed;
check_numbers: 0 unmatched. Spot-checked numbers (a13 verdict counts 6/8, SD 0.062 vs 0.223, calibration 10.0%/7.5%, pandemic
windows, Spain -3.37, 16-spec median -0.10) all match results.

Result over 391 issues: closed 276, limitation_accepted 40, human_required 39, justified 31, open 5.

## Judgement on the abstract and conclusions
They now match the evidence: weighting dependence (6 of 8 fits), small identifying variation, inconclusive pandemic comparison
(positive weighted, within pre-pandemic range unweighted, negative for 2024 window), simulation anti-conservativeness, and the
post hoc status of beta*. The FATAL R20-1 is closed because the claim is now "not supported but cannot be excluded".
Calibration caveat: for CRKP the simulated levels intervals contain the true beta* in only 13% of runs; the text calls CRKP
uninformative but does not report this.

## Still open
- R13-1 (MAJOR as rated; substantively minor): Abstract omits the gradient-boosting exception for CRKP forecasts.
- R19-16 (MODERATE): Section 2.6 is one very dense paragraph.
- R28-6 (MODERATE): Abstract 314 words, number-dense.
- R29-5 (MODERATE): no claim-level citation verification beyond DOI existence.
- R22-12 (MINOR): Fig 4 is 189 mm wide (limit 180); response claim wrong.

## Notes
- Items closed as limitation_accepted rest on stated limitations (selection of 20 countries, identification from 6% variation, few clusters,
  untested breakpoints). Items justified include R26-3 (no formal weighting-equality test; dependence reported descriptively).
- human_required: placeholders, cover letter/validation scope (R22-1), full-text similarity, WHO redistribution terms, AI-statement human decisions.
