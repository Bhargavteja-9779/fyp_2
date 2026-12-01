# Literature matrix summary (55 papers; literature/matrix.csv)

## WHAT EXISTS
- Foundational ecological evidence that consumption and resistance co-vary: cross-country European correlations (P01), pooled OR 2.3 (95% CI 2.2 to 2.5) in a meta-analysis (P02), and US state data on use distribution (P03). Counter-evidence: consumption was not significant once governance and infrastructure were included (P04; P31).
- EU-specific consumption-resistance association studies using ESAC-Net/EARS-Net: JIACRA IV (P15), spatiotemporal regressions (P20), a two-way fixed-effects MRSA panel (P26), E. coli panels with 0-3 year lags (P53), and mortality/cost associations (P29).
- Dynamic and asymmetric evidence: a 26-country distributed-lag/event-study panel finding resistance rises for at least 4 years after use increases while decreases have little identifiable impact (P17); resistance equilibria across 887 trajectories (P18); nonlinear thresholds (P07); hospital lags of 0 to 6 months (P23) or 2 to 4 months (P24); VAR spirals (P37, P38).
- Global elasticities with a 10% use-reduction counterfactual (P19).
- Target monitoring: progress on the five EU 2030 targets (P12), consumption forecasts (P13, P30), national targets (P14), and burden (P08-P11, P46).
- Surveillance caveats: MRSA/MSSA BSI trends adjusted for blood culture set rate (P35); incidence tracking blood culture utilisation (P48); age/sex structure of EARS-Net (P16, P27); COVID-era shocks (P25, P34, P36, P28, P55).
- Stewardship evaluations are mostly hospital or consumption-only (P39, P40, P41, P42, P47).

## WHAT IT FAILS TO ADDRESS
- None of the 55 abstracts tests whether meeting the -20% consumption target implies the three resistance-incidence targets. P12 reports both sets of indicators side by side without a model linking them; P13 and P30 forecast consumption only.
- Outcomes are mostly resistance percentages (P17, P18, P19, P26, P53), not the target metric (resistant-BSI incidence).
- Reported predictive evaluation is rare: dynamic-regression predictive capacity "appears limited" (P24); EARS-Net exact forecasting had limited advantage (P22); P37 shows association instability across years. No panel study reports locked out-of-sample validation.
- Blood-culture-rate bias is handled in only one EU trend paper (P35); no paper does so in a consumption-resistance model. No fluoroquinolone-restriction study with a population resistance outcome was retrieved (P49 is use-only).

## WHY IT MATTERS
The two target families are set independently (P12, P14). If resistance responds slowly or asymmetrically to falls in use (P17), or is driven largely by non-consumption factors (P04, P18, P31), meeting the consumption target could leave the resistance targets unmet. 3GC-resistant E. coli and carbapenem-resistant K. pneumoniae moved further from targets in 2025 (P12). Human consumption rose 2% (P52).

## WHAT THIS WORK ADDS
1. A quantitative coherence test: resistant-BSI incidence implied by a -20% consumption path versus each resistance target, with uncertainty.
2. Target-metric outcomes (incidence per 100 000), decomposed into total BSI incidence and resistant fraction, with blood-culture-rate sensitivity (P35, P48).
3. Within-country lagged models with separate coefficients for increases and decreases, extending P17 to incidence outcomes.
4. Locked temporal and leave-country-out validation, absent from P17-P21, P26, P53.

## HOW IT WILL BE TESTED
- Two-way fixed-effects distributed-lag models (as in P17, P26), with asymmetric terms; lead (placebo) terms and a negative-control drug-bug pair (P43, P50 show homologous-class specificity).
- Sensitivity: blood-culture-set adjustment (P35); COVID-year exclusion or indicators (P25, P34, P55); age/sex standardisation (P16, P27).
- Validation: train through an earlier year and test on later years, plus leave-country-out; compare against baselines (naive persistence, univariate forecasts as in P22, P44).
- Scenario: apply the fitted asymmetric coefficients to a -20% path (P13 country forecasts as a reference) and compare to targets (P12).
- Limits: ecological inference (P29, P19); possible reverse feedback of resistance on use (P37).
