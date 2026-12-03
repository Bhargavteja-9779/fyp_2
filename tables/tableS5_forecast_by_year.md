**Table S5. Forecast error by year and paired differences from persistence, held-out period 2020–2024 (post hoc; Amendment A12)**

| Pathogen–antimicrobial      | Model                                  |   2020 |   2021 |   2022 |   2023 |   2024 | Minus persistence, 2020–2024 (95% CI)   | Minus persistence, 2022–2024 (95% CI)   |
|:----------------------------|:---------------------------------------|-------:|-------:|-------:|-------:|-------:|:----------------------------------------|:----------------------------------------|
| MRSA                        | Persistence                            |   1.66 |   2.19 |   2.14 |   2.98 |   2.85 | reference                               | reference                               |
| MRSA                        | Country linear trend                   |   1.84 |   2.31 |   1.99 |   2.69 |   2.62 | -0.07 (-0.66 to 0.63)                   | -0.23 (-0.90 to 0.48)                   |
| MRSA                        | Exponential smoothing                  |   1.57 |   1.64 |   1.39 |   2.2  |   2.17 | -0.57 (-1.39 to 0.09)                   | -0.74 (-1.93 to 0.19)                   |
| MRSA                        | Two-way FE, no consumption             |   4.16 |   4.31 |   4.19 |   4.98 |   4.37 | 2.04 (0.66 to 3.57)                     | 1.85 (0.26 to 3.53)                     |
| MRSA                        | Gradient boosting                      |   1.98 |   2.1  |   2.28 |   2.48 |   2.05 | -0.17 (-1.32 to 0.88)                   | -0.38 (-1.80 to 0.93)                   |
| MRSA                        | FE + consumption lags (proposed)       |   4.18 |   5.1  |   5.11 |   5.73 |   4.53 | 2.57 (1.21 to 4.03)                     | 2.47 (1.15 to 3.78)                     |
| MRSA                        | FE + asymmetric consumption (proposed) |   4.12 |   4.95 |   4.82 |   5.47 |   4.44 | 2.40 (1.04 to 3.86)                     | 2.26 (0.83 to 3.62)                     |
| E. coli, 3GC-R              | Persistence                            |   1.67 |   1.83 |   1.82 |   2.08 |   2.52 | reference                               | reference                               |
| E. coli, 3GC-R              | Country linear trend                   |   2.01 |   2.02 |   2.28 |   2.86 |   3.12 | 0.47 (0.05 to 0.98)                     | 0.61 (0.10 to 1.21)                     |
| E. coli, 3GC-R              | Exponential smoothing                  |   1.67 |   1.83 |   1.82 |   2.08 |   2.52 | 0.00 (0.00 to 0.00)                     | 0.00 (0.00 to 0.00)                     |
| E. coli, 3GC-R              | Two-way FE, no consumption             |   1.57 |   2.07 |   2.2  |   2.5  |   2.91 | 0.26 (-0.15 to 0.73)                    | 0.40 (-0.06 to 0.93)                    |
| E. coli, 3GC-R              | Gradient boosting                      |   2.44 |   2.54 |   2.7  |   3.12 |   3.15 | 0.80 (0.53 to 1.14)                     | 0.85 (0.44 to 1.34)                     |
| E. coli, 3GC-R              | FE + consumption lags (proposed)       |   1.88 |   2.31 |   3.11 |   2.94 |   3.31 | 0.72 (0.28 to 1.18)                     | 0.99 (0.40 to 1.52)                     |
| E. coli, 3GC-R              | FE + asymmetric consumption (proposed) |   1.92 |   2.08 |   2.95 |   3.52 |   4.48 | 0.99 (0.24 to 1.86)                     | 1.51 (0.61 to 2.52)                     |
| K. pneumoniae, carbapenem-R | Persistence                            |   1.17 |   3.28 |   3.36 |   4.76 |   5.42 | reference                               | reference                               |
| K. pneumoniae, carbapenem-R | Country linear trend                   |   2.19 |   3.72 |   3.71 |   5.17 |   5.63 | 0.49 (-1.55 to 2.52)                    | 0.32 (-2.47 to 2.92)                    |
| K. pneumoniae, carbapenem-R | Exponential smoothing                  |   1.43 |   3.47 |   3.58 |   5.14 |   5.76 | 0.28 (-0.10 to 0.82)                    | 0.31 (-0.08 to 0.85)                    |
| K. pneumoniae, carbapenem-R | Two-way FE, no consumption             |   2.34 |   4.39 |   4.44 |   6.27 |   7.39 | 1.36 (-0.32 to 3.55)                    | 1.51 (-0.14 to 3.66)                    |
| K. pneumoniae, carbapenem-R | Gradient boosting                      |   1.46 |   3.12 |   2.92 |   4.16 |   5.05 | -0.25 (-2.43 to 1.31)                   | -0.47 (-3.62 to 1.99)                   |
| K. pneumoniae, carbapenem-R | FE + consumption lags (proposed)       |   2.19 |   4.57 |   3.98 |   5.36 |   6.66 | 0.96 (0.08 to 2.19)                     | 0.82 (-0.02 to 1.98)                    |
| K. pneumoniae, carbapenem-R | FE + asymmetric consumption (proposed) |   2.09 |   4.39 |   3.56 |   5.2  |   7.06 | 0.86 (0.03 to 2.04)                     | 0.76 (-0.20 to 1.98)                    |

MAE in percentage points by forecast year. Paired differences: mean over country-years of the model's absolute error minus that of persistence; 95% intervals from 1 999 country-bootstrap replicates (negative = better than persistence). Gradient boosting averaged over its two seeds.
