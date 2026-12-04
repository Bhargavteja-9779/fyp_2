# HANDOFF (updated 2026-12-02, review cycle 1 → cycle 2)

## Project in one paragraph
amr_2 asks whether meeting the EU 2030 human antibiotic consumption target (−20% vs 2019) can be expected to
deliver the EU 2030 resistant-BSI targets (MRSA −15%, 3GC-R E. coli −10%, CR K. pneumoniae −5%). Data: ECDC EARS-Net
(resistant/tested isolates) × ESAC-Net (DDD/1000/day, machine-readable report tables), 20 EU/EEA countries 2005–2019
(development), locked test 2020–2024, WHO GLASS non-EU replication. Journal: Frontiers in Public Health (IDEP).

## Current headline (manuscript v10, after review cycle 3 = R22–R29)
- Title: "Antibiotic consumption and resistance in 20 European countries compared with the associations required by
  the EU 2030 targets". Conclusion: 2005–2019 data do not support the expectation that a 20% consumption cut alone
  delivers the MRSA / 3GC-R E. coli targets, but cannot reliably exclude it (weighting dependence, A13: 6/8 fits;
  identifying variation SD 0.062 vs cut 0.223; verdict calibration 10%/7.5% false exclusion for isolate-weighted
  levels). Pandemic comparison inconclusive (A14/A15; windows, weights, placebo). CRKP uninformative.
- MRSA total-consumption specs: median −0.10 (range −1.97 to 0.51); E. coli all negative (median −0.71).
- Test-access log: 12 entries (notes in results/test_access_log_notes.md). Amendments A1–A15.

## Done
- Journal selection, guidelines, landscape, candidates, literature matrix (55), novelty map, benchmark gate v1 passed.
- Pre-registration + Amendments A1–A6, all runs, release run (test-access log: 8 entries).
- Manuscript v5 (manuscript/manuscript.md → render → DOCX), tables/figures from results/, 14 tests.
- Review cycle 1 complete: R00–R13, responses REVIEW/response_*.md, verifier rounds 1, 1b, 1c; tags review-R1..R4.

## Running (if the worker restarted, re-launch what is missing)
- NOTHING running. PAUSED by the user on 2026-12-04 (weekly usage limit; user continues from a new account).
- Cycle 4 state: R30 done (fixes pending). R31, R32, R33 interrupted: re-launch fresh. REVIEW/issues_R33.csv is
  a partial leftover without review_R33.md — delete it before re-running R33.

## Next three actions
1. Re-run cycle-4 batch 1 (R31 novelty/opus, R32 statistics/opus, R33 data/sonnet; roster REVIEW/cycle4_roles.md),
   then batch 2 (R34 competitor, R35 AE + busy reader, R36 final rejector/opus, R37 integrity).
2. Fix R30 items (see REVIEW/issues_R30.csv): word count (~8,300, recompute by script), checklist version/"8 entries"
   in AUTHOR_VERIFICATION_CHECKLIST.md, abstract "protocol-specified" vs post hoc wording, tool sentence in §2.1,
   scope statement/cover letter (Part K), EUR-Lex URL for ref 5. Then merge, respond (REVIEW/response_C4.md), verify.
3. Loop until two consecutive minor-only cycles, then Part K (final audit, cover letter, packaging).

## Pipeline commands
`bash scripts/launch_dev_runs.sh` (dev runs, resumable) · `python run_all.py --mode full --only a1` (Amendment A1)
· `python scripts/collect_results.py && python scripts/make_tables.py && python scripts/make_figures.py`
· `python scripts/render_manuscript.py && python scripts/build_docx.py && python scripts/check_numbers.py`
· `python scripts/style_lint.py manuscript/manuscript_rendered.md` · `python scripts/similarity_check.py`
· Set OMP_NUM_THREADS=1 when running several processes (CPU oversubscription).

## Known problems
- Journal speed: median 70 d (meets ≤ 90, not ≤ 60 preference).
- Git tag pushes refused by proxy; tag map in STATE/tags.md.
- EARS-Net lacks coverage → proportions modelled; incidence translation assumes total BSI unaffected.
- Test-access log: 12 entries — Methods 2.10 and results/test_access_log_notes.md.

## HUMAN BLOCKERS (only for final packaging; work continues)
- Author names/affiliations/CRediT/funding/COI, repository DOI (Zenodo), ethics confirmation, exact AI model/version
  attestation, Clarivate JCR confirmation — see manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
