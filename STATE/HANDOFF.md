# HANDOFF (updated 2026-12-01, session 1)

## Project in one paragraph
amr_2 asks whether meeting the EU 2030 human antibiotic consumption target (−20% vs 2019) is expected to deliver
the EU 2030 resistance-incidence targets (MRSA −15%, 3GC-resistant E. coli −10%, carbapenem-resistant
K. pneumoniae −5%). Design: country-year panels (ECDC EARS-Net resistance counts × ESAC-Net consumption),
two-way fixed-effects binomial GLMs with distributed lags and asymmetric (rise/fall) terms, locked temporal test
2020–2024, independent non-EU WHO GLASS validation, and target scenarios. Target journal: Frontiers in Public
Health (Infectious Diseases: Epidemiology and Prevention). Pre-registration: experiments/PREREGISTRATION.md.

## Done
- C.1 bootstrap; environment "fyp_2" (research hosts allow-listed); auto-resume scheduled task every 3 h.
- STEP 0–1: journal selection (Front Public Health; median 70 d; JIF 4.1 Q1) + author guidelines.
- STEP 2–3: landscape (search_log.csv), 17 candidates, kill test, siblings checked (STATE/siblings.md).
- STEP 4: literature matrix (55 papers, DOIs verified), novelty map v1, benchmark reference set (21) scored.
- F.2 pre-registration v1 (+3 deviations logged before any analysis).
- G.1 code: src/amrtargets, run_all.py (quick ≈2 min on CPU), 9 unit tests, CI, get_data.py.

## Interim development findings (2010–2019; not test data)
- Total J01 vs resistant proportion, within country (two-way FE): MRSA β_cum ≈ −1.97 (negative; null once
  country-specific trends are added), 3GCREC ≈ −0.6 to −1.0 (negative), CRKP ≈ +3 (wide CI). Placebo leads null.
- Implication: H1's positive association is NOT supported for MRSA/3GCREC at total-consumption level; class-specific
  exposures (pre-registered) are being run to interpret this. Report honestly; no reframing to hide the null.

## Running
- Background dev runs (results/logs/dev_*.log). If the worker restarts, relaunch with the same commands
  (run_all.py skips runs that have DONE): assoc loo scenario | sens | devcv (two pair groups).
- Subagent collecting real public peer-review reports (REVIEW/real_reviewer_patterns.md).

## Next three actions
1. Review ESAC extraction (spot-check values vs PDFs), write data/DATASETS.md and data/LEAKAGE_AUDIT.md,
   record checksums (`python scripts/get_data.py --record`).
2. Full development runs: `python run_all.py --mode full --only assoc scenario sens loo devcv` (commit per pair).
3. Release run (once, logged): `python run_all.py --mode full --only release_test glass --release --reason "pre-registered release run 1"`; then tables/figures, E.6 gate, manuscript.

## Known problems
- Speed: journal median 70 d meets ≤ 90 but not the ≤ 60 preference.
- Git tag pushes are refused by the proxy; tag→commit map in STATE/tags.md.
- EARS-Net lacks surveillance population coverage → incidence handled by decomposition (resistant proportion
  modelled; total BSI incidence assumed unaffected by consumption) — key limitation.
- Frontiers requires independent validation for computational public-data studies → Analysis D (GLASS non-EU).

## HUMAN BLOCKERS
- None. (Optional human check: confirm Front Public Health JCR Q1 on Clarivate.)
