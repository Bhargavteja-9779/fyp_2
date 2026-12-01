#!/usr/bin/env python3
"""E.6.4 gate: compare benchmark/our_scores.csv against benchmark/rubric_scores.csv.
Gate: every item >= reference median; novelty AND >=2 other items >= reference 75th percentile.
Usage: python scripts/benchmark_compare.py <version_k>  -> benchmark/benchmark_report_v<k>.md"""
import os
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ITEMS = ["novelty", "gap", "data", "baselines", "sensitivity", "statistics", "robustness", "insight",
         "reproducibility", "significance", "clarity"]
ref = pd.read_csv(os.path.join(ROOT, "benchmark/rubric_scores.csv"))
k = sys.argv[1] if len(sys.argv) > 1 else "1"
ours_path = os.path.join(ROOT, "benchmark/our_scores.csv")
lines = [f"# Benchmark report v{k}", "", f"Reference set n={len(ref)} (benchmark/reference_set.csv).", ""]
med, p75 = ref[ITEMS].median(), ref[ITEMS].quantile(0.75)
if not os.path.exists(ours_path):
    lines.append("our_scores.csv missing: gate NOT evaluated.")
    passed = False
else:
    ours = pd.read_csv(ours_path).iloc[-1]
    rows, n_top = [], 0
    for it in ITEMS:
        o = float(ours[it]); ge_med = o >= med[it]; ge75 = o >= p75[it]
        n_top += int(ge75 and it != "novelty")
        rows.append(f"| {it} | {o:g} | {med[it]:g} | {p75[it]:g} | {'yes' if ge_med else 'NO'} | {'yes' if ge75 else 'no'} |")
    all_med = all(float(ours[it]) >= med[it] for it in ITEMS)
    nov = float(ours["novelty"]) >= p75["novelty"]
    passed = all_med and nov and n_top >= 2
    lines += ["| item | ours | ref median | ref P75 | >= median | >= P75 |", "|---|---|---|---|---|---|"] + rows
    lines += ["", f"Total ours = {sum(float(ours[i]) for i in ITEMS):g}; reference total median = {ref[ITEMS].sum(axis=1).median():g}, max = {ref[ITEMS].sum(axis=1).max():g}",
              f"All items >= median: {all_med}; novelty >= P75: {nov}; other items >= P75: {n_top}",
              "Redundancy check (no reference paper makes our contribution redundant): see literature/novelty_map.md (manual).",
              f"**GATE {'PASSED' if passed else 'FAILED'}**"]
open(os.path.join(ROOT, f"benchmark/benchmark_report_v{k}.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines[-3:]))
sys.exit(0 if passed else 1)
