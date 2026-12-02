**Table 4. Out-of-sample accuracy on the locked test period 2020–2024 (models fitted to 2019 and earlier)**

| Pathogen–antimicrobial      | Model                                  |   MAE (pp) |   Isolate-weighted MAE (pp) |   80% interval coverage |   95% interval coverage |   Mean log score |
|:----------------------------|:---------------------------------------|-----------:|----------------------------:|------------------------:|------------------------:|-----------------:|
| MRSA                        | Persistence                            |      2.35  |                       2.775 |                   0.845 |                   0.969 |           -4.741 |
| MRSA                        | Country linear trend                   |      2.278 |                       2.256 |                   0.804 |                   0.918 |           -4.712 |
| MRSA                        | Exponential smoothing                  |      1.781 |                       2.42  |                   0.897 |                   0.969 |           -4.792 |
| MRSA                        | Two-way FE, no consumption             |      4.39  |                       2.528 |                   0.701 |                   0.866 |           -5.754 |
| MRSA                        | Gradient boosting                      |      2.176 |                       2.106 |                   0.866 |                   0.969 |           -5.062 |
| MRSA                        | FE + consumption lags (proposed)       |      4.918 |                       3.842 |                   0.649 |                   0.804 |           -5.628 |
| MRSA                        | FE + asymmetric consumption (proposed) |      4.75  |                       2.723 |                   0.608 |                   0.835 |           -5.75  |
| E. coli, 3GC-R              | Persistence                            |      1.975 |                       2.141 |                   0.887 |                   0.969 |           -5.56  |
| E. coli, 3GC-R              | Country linear trend                   |      2.445 |                       2.438 |                   0.928 |                   1     |           -5.809 |
| E. coli, 3GC-R              | Exponential smoothing                  |      1.975 |                       2.141 |                   0.887 |                   0.969 |           -5.56  |
| E. coli, 3GC-R              | Two-way FE, no consumption             |      2.238 |                       2.204 |                   0.835 |                   0.979 |           -5.508 |
| E. coli, 3GC-R              | Gradient boosting                      |      2.779 |                       2.945 |                   0.845 |                   0.979 |           -6.255 |
| E. coli, 3GC-R              | FE + consumption lags (proposed)       |      2.698 |                       2.793 |                   0.629 |                   0.907 |           -5.837 |
| E. coli, 3GC-R              | FE + asymmetric consumption (proposed) |      2.963 |                       2.037 |                   0.794 |                   0.918 |           -5.971 |
| K. pneumoniae, carbapenem-R | Persistence                            |      3.556 |                       2.484 |                   0.835 |                   0.928 |           -8.162 |
| K. pneumoniae, carbapenem-R | Country linear trend                   |      4.047 |                       3.12  |                   0.773 |                   0.897 |          -10.979 |
| K. pneumoniae, carbapenem-R | Exponential smoothing                  |      3.833 |                       2.449 |                   0.814 |                   0.938 |           -7.718 |
| K. pneumoniae, carbapenem-R | Two-way FE, no consumption             |      4.913 |                       3.695 |                   0.948 |                   0.959 |          -18.636 |
| K. pneumoniae, carbapenem-R | Gradient boosting                      |      3.309 |                       3.763 |                   0.866 |                   0.948 |           -8.207 |
| K. pneumoniae, carbapenem-R | FE + consumption lags (proposed)       |      4.516 |                       4.107 |                   0.938 |                   0.959 |          -14.188 |
| K. pneumoniae, carbapenem-R | FE + asymmetric consumption (proposed) |      4.419 |                       3.986 |                   0.948 |                   0.959 |          -17.869 |
