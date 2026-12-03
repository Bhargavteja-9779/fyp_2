# HANDOFF (updated 2026-12-02, review cycle 1 → cycle 2)

## Project in one paragraph
amr_2 asks whether meeting the EU 2030 human antibiotic consumption target (−20% vs 2019) can be expected to
deliver the EU 2030 resistant-BSI targets (MRSA −15%, 3GC-R E. coli −10%, CR K. pneumoniae −5%). Data: ECDC EARS-Net
(resistant/tested isolates) × ESAC-Net (DDD/1000/day, machine-readable report tables), 20 EU/EEA countries 2005–2019
(development), locked test 2020–2024, WHO GLASS non-EU replication. Journal: Frontiers in Public Health (IDEP).

## Current headline (manuscript v5, after review cycle 1 = R00–R13)
- Pre-registered H1 (positive within-country association) NOT supported for MRSA/3GC-R E. coli (negative, unstable sign).
- Required coefficient β*: MRSA 1.09, 3GC-R E. coli 0.65, CRKP 0.36.
- Of 20 total-consumption specifications (incl. long differences): MRSA supported 0 / excluded 11 / includes 9;
  E. coli 0 / 15 / 5; CRKP 3 / 0 / 17. Conclusion: no evidence the consumption target delivers MRSA/E. coli targets;
  exclusion is estimator-dependent; CRKP compatible but inconclusive.
- Integrity disclosures: amendments A1.6, A2.7–A2.9, A4–A6 committed with results (timing note); from A7 commit first.

## Done
- Journal selection, guidelines, landscape, candidates, literature matrix (55), novelty map, benchmark gate v1 passed.
- Pre-registration + Amendments A1–A6, all runs, release run (test-access log: 8 entries).
- Manuscript v5 (manuscript/manuscript.md → render → DOCX), tables/figures from results/, 14 tests.
- Review cycle 1 complete: R00–R13, responses REVIEW/response_*.md, verifier rounds 1, 1b, 1c; tags review-R1..R4.

## Running (if the worker restarted, re-launch what is missing)
- Benchmark v2 done (41; gate passed). Verifier 1d (REVIEW/verification_cycle1d.md) running.
- Cycle 2 batch 1: R14 (editor), R15 (novelty, opus), R16 (stats, opus), R17 (data) — roster REVIEW/cycle2_roles.md.
  Batch 2 after: R18 (competitor), R19 (AE), R20 (final rejector, opus), R21 (integrity).

## Next three actions
1. Verifier on open issues (REVIEW/issues.csv); fresh E.6 rescoring → benchmark/our_scores.csv row v2;
   `python scripts/benchmark_compare.py 2`.
2. Review cycle 2 with NEW reviewers R0, R2, R3, R5, R7, R10, R11, R12 (brief: REVIEW/reviewer_brief.md; tell them
   previous reviewers were too lenient); outputs REVIEW/review_C2_<role>.md / issues_C2_<role>.csv; merge, fix, verify.
3. Loop cycles until two consecutive minor-only cycles, then K (final audits, package).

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
- Test-access log has 3 reconciliation entries (2 failed runs due to coding errors) — explained in Methods 2.10.

## HUMAN BLOCKERS (only for final packaging; work continues)
- Author names/affiliations/CRediT/funding/COI, repository DOI (Zenodo), ethics confirmation, exact AI model/version
  attestation, Clarivate JCR confirmation — see manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
