.PHONY: setup data quick full test lint tables figures verify
setup: ; bash scripts/setup_env.sh
data: ; python3 scripts/get_data.py
quick: ; python3 run_all.py --mode quick
full: ; python3 run_all.py --mode full
test: ; python3 -m pytest -q tests
lint: ; ruff check src scripts tests run_all.py
tables: ; python3 scripts/make_tables.py
figures: ; python3 scripts/make_figures.py
verify: ; python3 scripts/verify_state.py
