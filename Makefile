.PHONY: setup data test quick full collect tables figures manuscript check all lint
setup: ; bash scripts/setup_env.sh
data: ; python3 scripts/get_data.py
test: ; python3 -m pytest -q tests
quick: ; OMP_NUM_THREADS=1 python3 run_all.py --mode quick          # synthetic smoke test -> results/quick_runs/
full: ; bash scripts/launch_dev_runs.sh                              # real-data development runs (hours)
collect: ; python3 scripts/collect_results.py
tables: ; python3 scripts/make_tables.py
figures: ; python3 scripts/make_figures.py
manuscript: ; python3 scripts/render_manuscript.py && python3 scripts/build_docx.py
check: ; python3 scripts/check_numbers.py && python3 scripts/style_lint.py manuscript/manuscript_rendered.md && python3 scripts/verify_state.py
all: collect tables figures manuscript check                          # regenerate everything from results/runs
lint: ; ruff check src tests run_all.py
