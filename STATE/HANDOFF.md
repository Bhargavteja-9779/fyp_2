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

## Running
- Subagent extracting ESAC-Net consumption tables from ECDC annual report PDFs into data/derived/
  (esac_consumption_long.csv, esac_consumption_panel.csv, ESAC_EXTRACTION_REPORT.md). If a new session finds
  these files missing, re-run the extraction (scripts/esac/) — the ECDC Power BI dashboard must not be scraped.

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
