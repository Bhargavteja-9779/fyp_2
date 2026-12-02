# Benchmark report v1

Reference set n=21 (benchmark/reference_set.csv).

| item | ours | ref median | ref P75 | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 3 | 3 | 3 | yes | yes |
| gap | 4 | 3 | 4 | yes | yes |
| data | 3 | 3 | 3 | yes | yes |
| baselines | 4 | 1 | 2 | yes | yes |
| sensitivity | 4 | 1 | 2 | yes | yes |
| statistics | 4 | 3 | 3 | yes | yes |
| robustness | 3 | 2 | 2 | yes | yes |
| insight | 3 | 3 | 3 | yes | yes |
| reproducibility | 4 | 2 | 2 | yes | yes |
| significance | 3 | 3 | 4 | yes | no |
| clarity | 4 | 3 | 4 | yes | yes |

Total ours = 39; reference total median = 27, max = 35
All items >= median: True; novelty >= P75: True; other items >= P75: 9
Redundancy check (no reference paper makes our contribution redundant): see literature/novelty_map.md (manual).
**GATE PASSED**
