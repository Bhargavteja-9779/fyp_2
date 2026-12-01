# E.5 Novelty map (v1, 2026-12-01)

Question: If EU/EEA countries meet the 2030 Council Recommendation target for human antibiotic consumption
(−20% vs 2019), what change in the incidence of the three target resistant bloodstream infections (MRSA,
third-generation-cephalosporin-resistant *E. coli*, carbapenem-resistant *K. pneumoniae*) does the empirical
consumption–resistance relationship imply, and is it consistent with the resistance targets?

Searches: `literature/search_log.csv` labels starting "PA " plus landscape queries; web search (extended) 2026-12-01.

| Work | What it contributes | What it does not do |
|---|---|---|
| ECDC, Euro Surveill 2026 (10.2807/1560-7917.ES.2026.31.46.2600974) | Monitors progress of the 5 EU targets 2019–2025, indicator by indicator | No model linking consumption to resistance; no test of target coherence |
| Naunyn-Schmiedeberg's Arch Pharmacol 2025 (10.1007/s00210-025-03887-5) | ARIMA forecasts of national consumption to 2040; most countries miss −20% | Consumption only; no resistance outcome |
| Euro Surveill 2026 national targets mapping (10.2807/1560-7917.ES.2026.31.34.2500976) | Maps nationally adopted consumption targets | Descriptive; no resistance link |
| J Antibiot 2023 (10.1038/s41429-023-00601-6) | Panel data: resistance rises after usage increases, little response to decreases; neighbour spillover | Outcome = resistance %; not EU target indicators (incidence); no out-of-sample validation; no target scenarios |
| PLoS Pathog 2025 (10.1371/journal.ppat.1012945) | 887 bug–drug–country trajectories 1998–2019; resistance reaches equilibria; consumption predicts equilibrium level | % resistance, ends 2019; no policy-target scenarios |
| PLoS Med 2026 (10.1371/journal.pmed.1005140) | Global elasticities (114 countries) of AMR prevalence to class consumption; 10% reduction counterfactual on burden | Global prevalence %, consumption estimates modelled; not EU target indicators; not incidence; no target-coherence test |
| Antibiotics (MDPI) 2025 (10.3390/antibiotics14040399) | ESAC-Net/EARS-Net 29 EEA countries, uni/multivariate associations of class use with 14 phenotypes | Cross-sectional/spatiotemporal correlation; no lag/asymmetry; no validation; no targets |
| Lancet Glob Health 2025 (10.1016/S2214-109X(25)00308-0) | IQVIA consumption 2010–21 and regional AMR associations | Regional/global; restricted data; no EU targets |
| OECD 2023 SPHeP-AMR (EU/EEA brief, grey literature) | Microsimulation of policy packages; resistance projected to 2035 | Assumption-driven policy effects; does not test whether the consumption target implies the resistance targets; not peer-reviewed |
| Nat Microbiol 2019 (10.1038/s41564-019-0410-0) | Nonlinear thresholds of use–resistance (single setting) | Not multi-country; no targets |
| Stud Health Technol Inform 2026 (10.3233/SHTI260945) | Forecasting/event prediction in EARS-Net series | Univariate; no consumption; no targets |

## Proposed study — the specific element no listed work has
1. A quantitative **coherence test of the paired EU 2030 targets**: projected change in resistant-BSI incidence
   implied by meeting the consumption target, with uncertainty, compared against each resistance target.
2. Outcome defined as the **target metric itself (incidence per 100 000 population)** rather than resistance %,
   decomposed into total BSI-isolate incidence × resistant proportion so that consumption effects on the
   resistant fraction and on overall incidence are separable.
3. **Asymmetric, lagged** exposure models (separate coefficients for consumption increases vs decreases),
   addressing the hysteresis reported by J Antibiot 2023, estimated within-country (two-way fixed effects) with
   placebo-lead and negative-control checks.
4. **Locked out-of-sample validation** (later years and leave-country-out) — none of the listed works validates
   the consumption–resistance model predictively, and Frontiers requires independent validation.

Evidence of absence: no peer-reviewed hit for target coherence in PubMed/OpenAlex queries "PA ..." (n=2, 9, 2 PubMed hits,
none relevant) and extended web search; ECDC and OECD documents describe monitoring/microsimulation only.
Status: NOT too close — proceed. Re-check in R2 (novelty reviewer) and before packaging.
