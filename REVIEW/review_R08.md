# Review R08 (Reproduction reviewer)

Scope: fresh clone of branch claude/amazing-albattani-bepjw7 (commit 05c51d6) in a clean directory, following only Makefile, scripts/setup_env.sh and scripts/get_data.py. README.md does not exist.

## Summary (3 sentences)
The paper associates antibiotic consumption with EU/EEA resistance proportions (EARS-Net, ESAC-Net) and evaluates forecasting and scenario targets against locked test periods. The downstream pipeline (tests, collect_results, tables, figures, manuscript rendering, number check) reproduces the committed artefacts exactly. The raw-data step, however, does not complete from the documented instructions: 2 of 5 checksums mismatch, one download fails because of a missing directory, and there is no README.

## What was run and the result
| Step | Result | Time |
|---|---|---|
| bash scripts/setup_env.sh (pip install -r requirements.txt; pip install -e .) | OK (Python 3.13.18; pins resolve) but dirties tracked src/amrtargets.egg-info/SOURCES.txt | 6 s |
| python scripts/get_data.py | 3 files present; 2 CHECKSUM MISMATCH (AMR_INFECT_MRSA, AMR_INFECT_ECOLI); 1 HUMAN BLOCKER (OWID GDP, curl exit 23) | 66 s |
| pytest tests | 13 passed | 6 s |
| run_all.py --mode quick --only assoc scenario devcv | OK but a silent no-op (resume skips committed DONE folders), 2 s; with --no-resume 99 s; only runtime_s, platform and commit in env.json differ in 95 files | 2 s / 99 s |
| collect_results.py | "351 metric groups"; results/metrics.json, statistics.json, raw_results.csv byte-identical to committed | 2 s |
| make_tables.py | all tables identical to committed | <1 s |
| make_figures.py | 5 PNGs byte-identical | 4 s |
| render_manuscript.py / build_docx.py | OK; manuscript_rendered.md identical; .docx differs in bytes (same size), verification_manuscript.csv rewritten (timestamps only) | <1 s |
| check_numbers.py | 0 unresolved placeholders, 0 unmatched numbers | <1 s |
| verify_state.py | 17 steps, 0 mismatches (script reads STATE/, which reviewers are not meant to rely on) | <1 s |
| run_all.py --mode full --only assoc --no-resume, after manually fetching OWID | assoc real-data runs reproduce (only runtime/env differ) | ~3 min |
| run_all.py --mode full --only sens --no-resume | did not finish within roughly 5 min of wall time; stopped by me, not verified | n/a |
| glass experiment | refuses without --release --reason (correct); not run | n/a |

## Issues
1. No README.md at repo root. The master prompt lists one; Makefile and CLAUDE.md are the only entry points, and CLAUDE.md is an agent-resume protocol, not user documentation. No stated Python version, runtime, OS, disk, or order of steps.
2. get_data.py checksum mismatch for two GHO files (AMR_INFECT_MRSA expected 5391e5e5..., got dcf711bf...; AMR_INFECT_ECOLI expected 7b28f13a..., got 39fea4be...). The live WHO API serves revised data, so the committed checksums cannot be matched by anyone. Only the locked GLASS external validation depends on them, but the script prints "source revised? see data/DATASETS.md" and continues without archiving a snapshot.
3. get_data.py fails for the OWID GDP file: curl is called before data/raw/owid/ exists, so it exits 23. Workaround mkdir -p data/raw/owid. Also curl -s without -f/-L hides HTTP errors, and the file has no entry in data/checksums.sha256 (grep -c owid = 0). Because the OWID series is a living dataset, the GDP covariate used in run_all.py lines 210-211 and 371 is unpinned.
4. Raw data are git-ignored (data/raw/ in .gitignore) and the pipeline depends on live third-party endpoints (ECDC Atlas, WHO GHO, OWID). No Zenodo/archive copy is offered, so exact reproduction after upstream revision is not guaranteed. Only 1 of the 5 raw checksums is in the verified-reproducible state.
5. "quick" mode is mislabelled for reproduction. It uses synthetic_panel(), not real data, and writes into the same results/runs tree as the real runs. Without --no-resume it silently does nothing (2 s) because the config hash matches committed DONE folders; with --no-resume it overwrites 95 tracked files (env.json and metrics.json differ only in runtime/platform/commit). The README-less user cannot tell that results/metrics.json comes from "full" real-data runs and that quick does not test them. No documented command re-creates the real-data results end to end (full + sens + release steps) with expected runtimes.
6. Reproducibility tooling dirties the tracked tree: src/amrtargets.egg-info/SOURCES.txt is committed and modified by pip install -e; verification_manuscript.csv timestamps are rewritten by render_manuscript.py; Final_Manuscript.docx is not byte-reproducible. check_numbers/diff-based verification therefore needs to exclude these.
7. Long-running experiments (sens in full mode) have no documented runtime or progress output; the Makefile has no target for collect_results, render_manuscript, build_docx or check_numbers, and make quick runs all experiments, not the subset named in the brief. Order of the post-processing steps (collect -> tables -> figures -> render -> docx -> check) is undocumented.
8. The glass and release steps cannot be reproduced by an outside reader without the locked-test --release flag and without the original GHO snapshot; test_access_log.csv is append-only, so a re-run adds entries and alters a tracked file.

## Positive findings
All 13 tests pass, results regenerate bit-identically from committed run folders, the number checker is clean, seeds and config hashes are recorded, and pinned requirements install on Python 3.13 in 6 s.

## Scores (1-10)
Novelty: n/a (not assessed; 5). Rigour: 6. Statistics: n/a (5). Reproducibility: 5. Clarity: 5. Journal fit: 6.

## Recommendation
Major (reproducibility documentation and data pinning only; computational integrity of committed results confirmed).
