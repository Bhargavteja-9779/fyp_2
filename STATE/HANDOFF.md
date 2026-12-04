# HANDOFF (updated 2026-12-02, review cycle 1 → cycle 2)

## Project in one paragraph
amr_2 asks whether meeting the EU 2030 human antibiotic consumption target (−20% vs 2019) can be expected to
deliver the EU 2030 resistant-BSI targets (MRSA −15%, 3GC-R E. coli −10%, CR K. pneumoniae −5%). Data: ECDC EARS-Net
(resistant/tested isolates) × ESAC-Net (DDD/1000/day, machine-readable report tables), 20 EU/EEA countries 2005–2019
(development), locked test 2020–2024, WHO GLASS non-EU replication. Journal: Frontiers in Public Health (IDEP).

## Current headline (manuscript v9, after cycle 3 batch 1 = R22–R25)
- Title is now a question. Conclusion: 2005–2019 surveillance data neither support nor reliably exclude that a 20%
  consumption cut delivers the MRSA / 3GC-R E. coli targets. Within-country associations not positive; exclusion of
  β* is weighting-dependent (A13: 6/8 fits); identifying variation SD 0.062 vs cut 0.223 (A14.1); pandemic
  2019–2022 cross-country coefficients MRSA 1.13, E. coli 1.04, CIs include β* (A14.6, logged). CRKP uninformative.
- β*: MRSA 1.09, E. coli 0.65, CRKP 0.36. Singer 2026 elasticities (0.36, 0.19) also below β*.
- Test-access log: 11 entries. Amendments A1–A14 (A7–A14 committed before running).

## Done
- Journal selection, guidelines, landscape, candidates, literature matrix (55), novelty map, benchmark gate v1 passed.
- Pre-registration + Amendments A1–A6, all runs, release run (test-access log: 8 entries).
- Manuscript v5 (manuscript/manuscript.md → render → DOCX), tables/figures from results/, 14 tests.
- Review cycle 1 complete: R00–R13, responses REVIEW/response_*.md, verifier rounds 1, 1b, 1c; tags review-R1..R4.

## Running (if the worker restarted, re-launch what is missing)
- Cycle 3 batch 2 on v9: R26 (competitor), R27 (AE), R28 (final rejector, opus), R29 (integrity).

## Next three actions
1. Commit verifier 2b + scorer; `python scripts/benchmark_compare.py 3`; fix remaining open items.
2. Cycle 3 with NEW reviewers R22–R29 (roles R0,R2,R3,R5,R7,R10,R11,R12; brief REVIEW/reviewer_brief.md).
3. Loop until two consecutive minor-only cycles, then Part K.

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
- Test-access log: 11 entries — Methods 2.10 lists them.

## HUMAN BLOCKERS (only for final packaging; work continues)
- Author names/affiliations/CRediT/funding/COI, repository DOI (Zenodo), ethics confirmation, exact AI model/version
  attestation, Clarivate JCR confirmation — see manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
