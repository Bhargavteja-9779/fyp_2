# Verification, cycle 2 (independent verifier)

Evidence checked: manuscript v6 (rendered and source), tables/*.md, all figures (viewed), results/metrics.json (a7-a9), results/a7_specs.csv, test_access_log.csv, PREREGISTRATION amendments A7-A9 (committed 12:25, 15:15 and 15:21 on 2026-12-03, before code/results commits 15:15-15:21), data/INFORMATION_FLOWS.md, checklist, references. Tests: 14 passed. check_numbers: 0 unmatched.

Confirmed: 2x2 estimator tally matches a7_specs.csv; MDE, G*, permutation p, A9 reconciliation chain, access log (9 entries) match the text. Protocol bootstrap interval is primary and the deviation is disclosed (2.10, A7.0). Wald asymmetry tests are in Table 2.

## Open (10)
- R13-1: Abstract still says consumption did not improve forecasts; gradient boosting (uses consumption) beat every consumption-free model for K. pneumoniae (3.31 vs 3.56). Add the exception to the abstract.
- R14-3: figures/fig5_trends.png footnote still reads "locked test period" (response says all replaced); fix and regenerate; check figS1 and figure file names.
- R14-10: Abstract is 344 words with ~26 numbers (was 318) although response says it was cut; cut as claimed.
- R09-17: Abstract has ~26 numbers vs requested max 12; 344 words.
- R17-10: No per-year MAE or bootstrap CIs vs persistence; stated reason (re-reading test outcomes) unconvincing since 2022-2024 MAE already computed.
- R11-7: Table S3 still shows replicate share 0.00 without "<0.002"/conditional caveat.
- R16-15: Permutation (run_all.py l.225-233) maps whole series between countries with different year spans; non-exchangeability not acknowledged in text.
- R11-15: Fig 2 shows one unlabelled MRSA class estimate (class not stated in figure/caption).
- R11-17: Table S1 does not report the four long-difference estimates (OLS/WLS, 2005/2010).
- R09-20: style_lint: 6 "robust" warnings, sentence-length SD 19.4; long sentences in 2.5/2.6 not split.

## Other notes for authors
- Section 3.2 gives the CRKP bootstrap upper bound as 9.90; abstract and Table 3 give 9.91 (results: 9.9054). Harmonise.
- Abstract/Section 3.2 sentence "only unweighted difference estimators could not exclude beta* for MRSA" holds for the 2x2 set, but unweighted levels starting 2012 also do not exclude it (Table S4); say so.
- R16-2, R17-1 to R17-3, R18-x: analyses were run (A7/A8) and quoted numbers match results; closed.

## Non-open dispositions
human_required: R14-1, -2, -4, -5, -8, -9, -13, R21-4, -5, -7, -9 (placeholders, DOI, external similarity, WHO terms, model IDs, ethics).
limitation_accepted: R15-8, R17-4, R17-13. justified: R03-9, R14-7, -14, R15-9, -13, R16-13, R17-6, -11, R18-6, -11. All other previously open rows closed.
