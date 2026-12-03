# EU 2030 antibiotic consumption and resistance targets — country-panel analysis

Code, derived data and results for the manuscript *"Antibiotic consumption–resistance associations in 20 European
countries are weaker than the EU 2030 MRSA and cephalosporin-resistant Escherichia coli targets require: a
country-panel study"* (target journal: Frontiers in Public Health).

The study links ECDC EARS-Net resistance counts with ESAC-Net antibiotic consumption (DDD per 1 000 inhabitants per
day) for EU/EEA countries, estimates within-country consumption–resistance associations, derives the coefficient each
EU 2030 resistance target would require from a 20% consumption cut (β\*), and compares it with the evidence.
Protocol and amendments: `experiments/PREREGISTRATION.md`.

## Quick start (CPU only, Python 3.13)

```bash
bash scripts/setup_env.sh                 # pip install -r requirements.txt && pip install -e .
python scripts/get_data.py                # downloads EARS-Net (ECDC Atlas), WHO GHO, OWID; verifies SHA-256
python -m pytest -q tests                 # 13 unit tests (~10 s)
OMP_NUM_THREADS=1 python run_all.py --mode quick   # synthetic smoke test (~2 min) -> results/quick_runs/ (untracked)
```

Regenerate every number, table, figure and the manuscript from the committed run folders (or simply `make all`):

```bash
python scripts/collect_results.py         # results/metrics.json, statistics.json, raw_results.csv
python scripts/make_tables.py             # tables/*.csv|md
python scripts/make_figures.py            # figures/*.png|tif
python scripts/render_manuscript.py       # manuscript/manuscript_rendered.md (fills {{placeholders}}, Crossref refs)
python scripts/build_docx.py              # manuscript/Final_Manuscript.docx
python scripts/check_numbers.py           # every number in the DOCX traced to results/
python scripts/style_lint.py manuscript/manuscript_rendered.md
```

Re-run the analyses on real data (development period only; several hours on 4 cores; resumable):

```bash
bash scripts/launch_dev_runs.sh           # assoc, scenario, loo, sens, devcv (one thread per process)
OMP_NUM_THREADS=1 python run_all.py --mode full --only a1 a2 a2b   # post hoc amendments A1–A2
```

The locked test period (2020–2024) and the WHO GLASS external set are evaluated only with
`--release --reason "<text>"`; every access is appended to `results/test_access_log.csv`
(`run_all.py --mode full --only release_test glass a3 --release --reason ...`).

## Data

| Source | Access | Licence | In Git? |
|---|---|---|---|
| EARS-Net, ECDC Surveillance Atlas dataset 2080 | `scripts/get_data.py` (REST API) | CC BY 4.0 (ECDC attribution) | raw file no (`data/raw/`, checksum pinned); country-year counts R and N appear in `results/runs/*/predictions.csv` |
| ESAC-Net consumption, ECDC annual reports | values transcribed from machine-readable report tables (`scripts/build_exposure.py`, provenance per value) | CC BY 4.0 (ECDC attribution) | yes, `data/derived/` |
| WHO GLASS (GHO OData) | `scripts/get_data.py` | WHO terms (authors to confirm redistribution) | raw no; the rows used are archived in `data/derived/glass_panel_used.csv` because WHO revises GHO data |
| GDP per capita, population (OWID / World Bank) | `scripts/get_data.py` | CC BY 4.0 | no |

The ESAC-Net interactive database (Power BI) has no export; see `data/derived/ESAC_EXTRACTION_REPORT.md` for how
consumption tables were obtained from the ECDC report PDFs and xlsx annexes (`scripts/esac/`). Data documentation:
`data/DATASETS.md`; leakage audit: `data/LEAKAGE_AUDIT.md`.

## Layout

`src/amrtargets/` (data loaders, panel construction, models M0–M6, association, scenario, β\* and multiverse code),
`run_all.py` (all experiments; results in `results/runs/<experiment>/<config_hash>/seed_k/`), `config/` (experiment
settings), `scripts/` (data, tables, figures, manuscript, checks), `tests/`, `REVIEW/` (simulated peer review and
responses), `STATE/` (project log and decisions), `journal_selection/`, `literature/`, `benchmark/`.

## Licence and citation

Code: MIT (see `LICENSE`). Please cite the article (see `CITATION.cff`) and ECDC/WHO as data sources.
Generative AI (Claude Code, Anthropic) assisted with code, analysis and drafting; see the manuscript's Generative AI
statement.
