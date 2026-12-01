# Real reviewer-report patterns for ecological consumption-resistance / AMR forecasting studies

Collected 2026-12-01 from PubMed Central (E-utilities, db=pmc; JATS `<sub-article>` elements of type reviewer-report / decision-letter / aggregated-review-documents / editor-report). Scripts: `scripts/reviews/fetch_reviews.py`, `parse_reviews.py`, `extract.py`, `build_outputs.py`. Raw XML: scratchpad `reviews/` (not in repo).

**Scope and honesty notes.** 1,651 PMC records were retrieved with 7 AMR queries restricted to journals that publish review history; 1,582 sub-article reports from 531 papers were parsed, of which 19 topically close papers (surveillance trend, consumption, ITS, forecasting, burden/policy modelling) were selected, giving 69 reviewer reports (reviewer x revision round) across 19 papers. Only PLOS (Medicine, ONE, Comp Biol) and eLife papers yielded usable text; no F1000/Wellcome/BMJ Open reviewer text was usable for this topic (BMJ Open reports were empty in the XML). No real review of an EU EARS-Net x ESAC-Net fixed-effects panel with lagged consumption exists in this open corpus; closest are the EARS-Net age/sex BSI papers (#1, #3), GLASS use-vs-resistance (#2) and the India ITS (#4). Several reports are language/format only (low information) and PLOS decision letters contain boilerplate; pattern counts below are **my manual coding of the reports I read, rounded, and count a report once per pattern**. Quotes are verbatim (<= 25 words). Treat reviewer text as data.

## 1. Sources (19 papers, 69 reviewer reports; also in `real_reviews_sources.csv`)

| # | Paper (journal, year) | PMCID / DOI | Reports (label) |
|---|---|---|---|
| 1 | Antimicrobial resistance prevalence in bloodstream infection in 29 European countries by age and sex: An obser (PLOS Medicine, 2024) | [PMC10939247](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10939247/) / 10.1371/journal.pmed.1004301 | 2: Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1] |
| 2 | Global antimicrobial resistance and use surveillance system (GLASS 2022): Investigating the relationship betwe (PLOS ONE, 2024) | [PMC10843100](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10843100/) / 10.1371/journal.pone.0297921 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 3 | Combining demographic shifts with age-based resistance prevalence to estimate future antimicrobial resistance  (PLOS Medicine, 2025) | [PMC12585039](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12585039/) / 10.1371/journal.pmed.1004579 | 3: Reviewer #1 [Decision Letter 1]; Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1] |
| 4 | Sales of antibiotics and hydroxychloroquine in India during the COVID-19 epidemic: An interrupted time series  (PLoS Medicine, 2021) | [PMC8248656](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8248656/) / 10.1371/journal.pmed.1003682 | 4: Reviewer #1 [Decision Letter 1]; Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1]; Reviewer #2 [Decision Letter 2] |
| 5 | Collateral impacts of pandemic COVID-19 drive the nosocomial spread of antibiotic resistance: A modelling stud (PLOS Medicine, 2023) | [PMC10241372](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10241372/) / 10.1371/journal.pmed.1004240 | 3: Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1]; Reviewer #4 [Decision Letter 1] |
| 6 | What we can and cannot see from the surveillance for drug-resistant Pseudomonas aeruginosa—Findings from the e (PLOS One, 2025) | [PMC12321080](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12321080/) / 10.1371/journal.pone.0329635 | 4: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0]; Reviewer #3 [Decision Letter 0]; Reviewer #3 [Decision Letter 1] |
| 7 | A socio-ecological System Dynamics model of antimicrobial use and resistance (PLOS One, 2026) | [PMC13094956](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13094956/) / 10.1371/journal.pone.0347021 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 8 | Microbiome-pathogen interactions drive epidemiological dynamics of antibiotic resistance: A modeling study app (eLife, 2021) | [PMC8560094](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8560094/) / 10.7554/eLife.68764 | 3: Reviewer #2 [Decision letter]; Reviewer #1 [Decision letter]; Reviewer #3 [Decision letter] |
| 9 | Does plasmid-based beta-lactam resistance increase E. coli infections: Modelling addition and replacement mech (PLoS Computational Biology, 2022) | [PMC8947615](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8947615/) / 10.1371/journal.pcbi.1009875 | 6: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0]; Reviewer #3 [Decision Letter 0]; Reviewer #1 [Decision Letter 1]; Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1] |
| 10 | Global, regional, and national estimates of the impact of a maternal Klebsiella pneumoniae vaccine: A Bayesian (PLOS Medicine, 2023) | [PMC10270628](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10270628/) / 10.1371/journal.pmed.1004239 | 4: Reviewer #1 [Decision Letter 1]; Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1]; Reviewer #3 [Decision Letter 2] |
| 11 | One Health surveillance of colistin-resistant Enterobacterales in Belgium and the Netherlands between 2017 and (PLOS ONE, 2024) | [PMC10890735](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10890735/) / 10.1371/journal.pone.0298096 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 12 | A national survey of antibacterial consumption in Sri Lanka (PLoS ONE, 2021) | [PMC8439449](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8439449/) / 10.1371/journal.pone.0257424 | 6: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0]; Reviewer #3 [Decision Letter 0]; Reviewer #4 [Decision Letter 1]; Reviewer #5 [Decision Letter 1]; Reviewer #6 [Decision Letter 2] |
| 13 | Veterinary consumption of highest priority critically important antimicrobials and various growth promoters ba (PLoS ONE, 2022) | [PMC9473402](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9473402/) / 10.1371/journal.pone.0273821 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 14 | Economic value of gonorrhea resistance testing in the United States: A multi-perspective modeling study (PLOS Medicine, 2026) | [PMC13792680](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13792680/) / 10.1371/journal.pmed.1005073 | 5: Reviewer #1 [Decision Letter 1]; Reviewer #2 [Decision Letter 1]; Reviewer #3 [Decision Letter 1]; Reviewer #1 [Decision Letter 2]; Reviewer #3 [Decision Letter 2] |
| 15 | Antibacterial consumption before, during, and after the COVID-19 pandemic in a tertiary care pediatric hospita (PLOS One, 2025) | [PMC12445463](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12445463/) / 10.1371/journal.pone.0329220 | 3: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0]; Reviewer #1 [Decision Letter 1] |
| 16 | Ethiopian antimicrobial consumption trends in human health sector: A surveillance report 2020–2022 (PLOS One, 2025) | [PMC11870371](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11870371/) / 10.1371/journal.pone.0319295 | 7: Reviewer #2 [Decision Letter 0]; Reviewer #3 [Decision Letter 1]; Reviewer #4 [Decision Letter 1]; Reviewer #5 [Decision Letter 1]; Reviewer #6 [Decision Letter 1]; Reviewer #4 [Decision Letter 2]; Reviewer #4 [Decision Letter 3] |
| 17 | Comparison of antibiotic use and antibiotic resistance between a community hospital and tertiary care hospital (PLOS ONE, 2023) | [PMC10124824](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10124824/) / 10.1371/journal.pone.0284806 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 18 | A three years antimicrobials consumption in Ethiopia from 2017 to 2019: A cross- sectional study (PLOS ONE, 2023) | [PMC10079031](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10079031/) / 10.1371/journal.pone.0284038 | 2: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0] |
| 19 | Forecasting drug resistant HIV protease evolution (PLOS Computational Biology, 2026) | [PMC12858072](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12858072/) / 10.1371/journal.pcbi.1013913 | 7: Reviewer #1 [Decision Letter 0]; Reviewer #2 [Decision Letter 0]; Reviewer #3 [Decision Letter 0]; Reviewer 1 [Decision Letter 1]; Reviewer #1 [Decision Letter 1]; Reviewer #3 [Decision Letter 1]; Reviewer #1 [Decision Letter 2] |

Reports read most closely: #1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16; skimmed: #11, 17, 18 (mostly formatting/clarity comments), #19 = HIV protease forecasting (only Reviewer 1 read in detail).

## 2. Recurring criticism patterns

Count = number of reviewer reports (out of 69, approximate) where the point was raised; "E" = also raised in editor requests.

### P1. Surveillance data are opportunistic / not representative; surveillance system changes over time (about 10 reports, 8 papers)
- "These rely on EARs-NET data which are I think opportunistic... Differences in sampling and processing will therefore have the potential to create apparent differences between countries" (Reviewer #3, #1).
- "Can the authors... explain how the decreasing trend they observed is true and not a product of some unaccounted for confounders?... change in the commitment and efficiency of those in charge of the surveillance" (Reviewer #3, #6).
- Pre-empt: report per-country/year isolate counts, lab coverage, blood-culture rates per 1,000 admissions, and the number of labs reporting; show results with isolate-count thresholds (e.g. n>=10/30), country-specific coverage changes (e.g. Greece/Italy/Spain network changes), and a sensitivity analysis restricted to stable-reporting countries. State that EARS-Net is passive and opportunistic.

### P2. Confounding by unmeasured time-varying and structural factors (about 6 reports, 5 papers)
- "The contribution of the confounding factors may be elaborated under the study limitations" ... low-consumption high-resistance countries may reflect stewardship/infection-control capacity (Reviewer #1, #2).
- "Another relevant question is whether we can assume that age in itself does not influence the incidence of BSI" (Reviewer #1, #3).
- Pre-empt: include or discuss infection prevention (hand hygiene, MRSA screening), hospital-admission density, vaccination, travel/migration, food-animal use, income; use country and year fixed effects plus country-specific trends; report E-value-style or leave-one-covariate-out sensitivity; do not interpret residual correlation as causation.

### P3. Spurious correlation from common trends, autocorrelation, seasonality (about 5 reports, 3 papers)
- "There is a risk with this approach of an inflated correlation coefficient due to common underlying trends captured as an 'association'" (Reviewer #2, #4).
- Autocorrelation was noted in the original formulation and "Box-Jenkins... objective is to forecast, rather than the comparison between past data series, is not clear" (Reviewer #1, #15).
- "Kindly apply statistical analysis... Mann-Kendall trend test" (Reviewer #6, #16).
- Pre-empt: show residual ACF/Durbin-Watson/Wooldridge test, panel unit-root or first-difference robustness, de-trended and first-difference models, cluster-robust (country) SE, and placebo (lead) terms. Avoid raw Pearson correlation of trending series.

### P4. Ecological fallacy / country-level aggregation and cross-country comparability (about 5 reports, 4 papers)
- "Drawing a direct correlation of the AMCs of participating countries with the resistance may not necessarily provide an accurate picture... owing to the varying data sources" (Reviewer #1, #2).
- "it is hard to make direct comparisons due to differing methodologies" (summarised by Reviewer #1, #13).
- Pre-empt: state explicitly that inference is population-level, not individual; harmonise DDD/DID and resistance definitions (EUCAST breakpoint changes); acknowledge within-country heterogeneity (hospital vs community, age, species) and avoid individual-risk statements.

### P5. Causal language and overstated "impact/effect/demonstrates" (about 6 reports incl. editors, 5 papers; E)
- "The authors cannot say that 'Our model demonstrates how...'... being only in silico modelisation, it cannot 'demonstrate' such things" (Reviewer #4, #5).
- Editor: "'Effect of' should be used only if causality can be inferred, i.e., for an RCT" (#1, #3); "I am not sure the paper really addresses impact" (Reviewer #3, #1); "There are several claims of under-estimation. As the truth is unknown it is hard to call it under-estimation" (Reviewer #3, #3).
- Pre-empt: use "associated with"/"projected under assumptions"; put study design (ecological panel; scenario model) in title/abstract; label EU-2030 scenarios as conditional projections, not predictions of policy effect.

### P6. Reverse causation and feedback between use and resistance (1-2 reports; only indirect; a gap in the corpus)
- System-dynamics reviewers praise but also question the feedback "whether information feedbacks shorten harmful oscillatory dynamics" and require justification of how susceptibility drives prescribing (Reviewer #1/#2, #7).
- No real reviewer in this sample explicitly wrote "reverse causality" for a panel study; it is nonetheless the standard objection (resistance -> switch to broader agents -> higher consumption of second-line classes). Pre-empt: lead-lag (Granger-style) tests, class-switching analyses (e.g. fluoroquinolone resistance -> cephalosporin use), instrument/lagged-exposure designs, and state limits.

### P7. Unjustified lag/interval/specification choices and researcher degrees of freedom (about 5 reports, 4 papers)
- "a specific concern is the inclusion of age^2 as an explanatory variable... At a minimum, an additional sensitivity analysis without this variable would be recommended" (Reviewer #2, #1).
- "In our main analysis we exclude individuals aged 0... This feels rather stark. Why 1 not 2? Or 10?" (Reviewer #3, #1).
- "I think more justification of the choices made is needed" for the time-series analysis (Reviewer #3, #4).
- Pre-empt: pre-specify lag structure (AIC/BIC across 0-4 years, report all), show results for each lag, justify with pharmacology/ecology (resistance persistence), and give a specification curve.

### P8. Multiple testing across bug-drug combinations (about 2 reports, 1 paper)
- "The main concern has to do with the multiple hypothesis testing issue. Although this issue is less severe in the case of a multilevel Bayesian analysis... there is a need to explain why" (Reviewer #2, #1).
- Pre-empt: report the number of bug-drug-class pairs tested, apply Benjamini-Hochberg/Holm or hierarchical partial pooling, and present effect sizes with intervals rather than significance stars.

### P9. Data quality, missing data and denominators (about 9 reports, 7 papers)
- "Data however is far from complete since many potential sources have not been able to provide usable data (ie only 12/78 private importers have submitted usable data)" (Reviewer #3, #12).
- "Data cleaning and analysis of missing data was reported previously. I would include the missing data component here" (Reviewer #3, #3).
- Consumption estimated from imports "equals the consumed" ignores informal export and expiry (Reviewer #2, #16).
- Pre-empt: describe ESAC-Net coverage (community vs hospital, reimbursement vs sales data, years with missing hospital data), denominators for resistance (isolates per country-year), imputation approach with sensitivity, and DID vs DDD caveats.

### P10. Proprietary/unclear data provenance and measurement validity (about 4 reports, 3 papers)
- "without information about the proprietary method that is used to estimate national data... possibility that this method becomes biased under unusual conditions" (Reviewer #2, #4).
- "how long lag-time would you expect from the data sold... to the actual sale to patients" (Reviewer #1, #4).
- Pre-empt: cite ECDC/ESAC methodology documents, state exact definitions (ATC J01, DID, resistant = R or I vs R), data download dates and versions.

### P11. Model assumptions weakly justified; structural uncertainty (about 12 reports, 7 papers)
- "the strength of the study results are highly dependant on the validity of assumptions made for building the study model" (Reviewer #2, #5).
- "The testing of the hypotheses is highly conditional on the set up of the model" (Reviewer #2, #9).
- "The authors must explicitly justify why anecdotal confidence is modelled as a smooth stock variable" (Reviewer #2, #7).
- Pre-empt: tabulate every assumption; state functional-form assumptions for the consumption-resistance relation (linear, no saturation), the 2030 target scenarios (instantaneous vs gradual), and test alternatives.

### P12. Parameters not calibrated/validated; "black box" (about 6 reports, 5 papers)
- "data sources and assumptions and initial values that go into the model are not described well, which gives the impression that the results are generated from a 'black box'" (Reviewer #1, #10).
- Model "appears to be parameterized from published data and scenario assumptions rather than fitted or calibrated... state this explicitly" (Reviewer #2, #14).
- eLife editors: "it was often not completely clear how and why parameters were chosen" (#8).
- Pre-empt: parameter table with source and uncertainty; rolling-origin/hold-out forecast validation (e.g. fit to 2002-2018, predict 2019-2023), compare against naive/ARIMA benchmarks, report calibration and coverage of prediction intervals.

### P13. Uncertainty quantification, priors and sensitivity analyses (about 7 reports, 4 papers; E)
- "does not help with reducing bias at all, and increasing the uncertainty of the estimate does not mean reducing bias" (re uniform prior; Reviewer #3, #10).
- "the authors should specify whether the reported uncertainty intervals reflect parameter uncertainty, stochastic simulation uncertainty, or both" (Reviewer #2, #14).
- "a sensitivity analysis assuming delayed resistance results would strengthen the conclusions" (Reviewer #2, #14).
- Pre-empt: propagate parameter, model (lag choice) and scenario uncertainty into forecast intervals; separate them; show tornado/one-way sensitivity.

### P14. Overfitting / forecast validation (about 3 reports, 2 papers; weak signal)
- Reviewers asked why Box-Jenkins forecasting was used when the goal was comparison (#15), asked whether a model is "validated" (Reviewer #2, #7), and an HIV forecasting review wanted evidence the method predicts independent data (#20).
- Pre-empt: out-of-sample, blocked (leave-country-out and leave-last-years-out) validation, parsimonious lag set, penalised alternatives, and honest statement that long-horizon (2030) forecasts extrapolate beyond the observed range.

### P15. Reproducibility: code, data availability, notation (about 8 reports, 6 papers; E)
- "the study should be completely replicable... code... posted in a public GitHub repo... set the random number generator seed" (Reviewer #1, #14).
- "Data used in the study are not fully available" (Reviewer #3, #10); PLOS requires code deposition (editor, #3).
- "The models use notation that is never defined (e.g., what do the subscripts i and c refer to)" (Reviewer #3, #3).
- Pre-empt: repository with code, data checksums, seeds, environment lockfile, and Zenodo DOI; define all indices.

### P16. Scope/selection rationale for organisms, drugs, countries (about 5 reports, 4 papers)
- "stronger rationale/justification for limiting their analysis to blood stream infections and specifically E. coli and K. pneumonia, and also for the selected countries" (Reviewer #2, #2).
- "why the key bug-drug combinations were chosen? Aminopenicillin resistance among E. coli... these antibiotics have long been replaced" (Reviewer #1, #3).
- Pre-empt: state inclusion rules (pathogen-drug pairs with sufficient years, matched ATC class), and why class-level consumption matches the resistance outcome (e.g. fluoroquinolone use vs FQ-resistant E. coli).

### P17. Statistical reporting: exact p-values, formal tests, descriptive-only analysis (about 6 reports, 5 papers; E)
- "State the actual p value... 0.0737 is not significant by your assumption of 0.05" (Reviewer #2, #2).
- "a formal statistical comparison does not seem to have been made" (Reviewer #1, #15); "your tables are inherently descriptive" (Reviewer #6, #16).
- Pre-empt: report coefficients with 95% CI and exact p, state the effective sample size (country-years) and clustering.

### P18. Limitations absent, buried, or not separated (about 7 reports incl. editors; E)
- "The weaknesses of the paper are numerous, and not summarized in the Limitations section" (Reviewer #2, #13).
- "Study limitations should be clearly articulated and separated from the conclusion section" (Reviewer #2, #2).
- Editors require "a statement about methodology limitations" and non-technical limitation bullets (#1, #3, #4).
- Pre-empt: dedicated limitations section covering P1-P14.

### P19. Generalisability and extrapolation (about 6 reports, 5 papers)
- "the interviewee size... limits the generalizability" (Reviewer #1, #6); extrapolation from sampled locations needs "assumes the fraction... is homogeneous" (Reviewer #2, #10); "within-group heterogeneity is not represented" (Reviewer #2, #14); ask to explain results "useful information for other countries" (Reviewer #3, #16).
- Pre-empt: restrict claims to EU/EEA country-years; show heterogeneity across country groups (north/south), and avoid extrapolating to non-EU or to hospital settings.

### P20. Policy relevance overclaims / unsupported policy implications (about 4 reports; E)
- PLOS ONE editor: "PLOS ONE does not publish policy papers, so please ensure that the policy implications of the findings are supported by the data" (#12/Ethiopia-Norway; paper PMC8121293, not in table).
- "Please revise to provide a more nuanced and balanced interpretation of your findings" (editor, #1).
- Others asked for causes of trends/targets to be linked to evidence (Reviewer #3, #16; Reviewer #4, #16).
- Pre-empt: present EU-2030 targets as counterfactual scenarios conditional on estimated associations; show the sensitivity of the projected resistance change to the coefficient's CI.

### P21. Concurrent shocks and co-interventions (COVID-19, new drugs, system changes) (about 5 reports, 4 papers)
- "Please inform if new antibiotics were incorporated during the study period... if the Pharmacy system was the same" (Reviewer #2, #15).
- "More subtlety is needed around why a patient might receive an antibiotic" in COVID (Reviewer #3, #4).
- Pre-empt: year dummies, exclusion of 2020-2021 as a sensitivity, and a dated list of policy/lab-standard changes (EUCAST version changes).

### P22. Biological mechanism assumptions for resistance dynamics (about 4 reports, 3 papers)
- "The ecological competition between resistant and antibiotic-susceptible bacteria is not always proven... (Boyce Effect)" (Reviewer #3, #5).
- Resistant infections may arise "in addition to or instead of susceptible infections" (Reviewer #2, #9).
- Susceptibility treated as renewable "without biological mapping" (Reviewer #2, #7).
- Pre-empt: discuss reversibility, fitness costs and persistence; justify why lagged consumption should drive resistance on a population scale.

### P23. Presentation, language, figure clarity (about 12 reports; low value)
- "Figure 1 conveys a lot of information and could be made clearer" (Reviewer #3, #1); "obscure the fitted curves and uncertainty intervals" (editor, #1).
- Pre-empt: accessible colours, separate panels, defined abbreviations.

## 3. Checklist for reviewers of our manuscript (one line per pattern)

- [ ] P1 Are EARS-Net coverage, isolate counts, passive/opportunistic sampling and reporting changes shown, with stable-reporting sensitivity?
- [ ] P2 Are infection control, admissions, vaccination, income and other time-varying confounders handled (FE + trends + sensitivity)?
- [ ] P3 Are autocorrelation, common trends and seasonality tested; are first-difference/de-trended models reported?
- [ ] P4 Is inference explicitly population-level (no ecological fallacy), with harmonised definitions?
- [ ] P5 Is causal wording avoided ("associated", "projected under assumptions")?
- [ ] P6 Is reverse causation/class switching assessed with lead-lag or placebo tests?
- [ ] P7 Is lag length pre-specified and all lags reported (specification curve)?
- [ ] P8 Is the number of bug-drug tests stated and multiplicity controlled?
- [ ] P9 Are ESAC-Net completeness, missing-data handling and denominators described?
- [ ] P10 Are data sources, versions, definitions (DID, R vs I+R) and download dates documented?
- [ ] P11 Are all model assumptions (functional form, scenario shape) tabulated and tested?
- [ ] P12 Is forecast validated out-of-sample against naive/ARIMA benchmarks, with parameters sourced?
- [ ] P13 Are parameter, lag-choice and scenario uncertainty propagated and separated, with sensitivity analyses?
- [ ] P14 Is overfitting addressed (leave-country-out, blocked CV) and long-horizon extrapolation flagged?
- [ ] P15 Are code, data, seeds, environment and notation available and defined?
- [ ] P16 Is the choice of organisms, drugs, countries and years justified (class-matched exposure/outcome)?
- [ ] P17 Are exact p-values, CIs, N (country-years) and clustering reported?
- [ ] P18 Is there a dedicated limitations section covering the above?
- [ ] P19 Are claims confined to EU/EEA country-years and heterogeneity across regions shown?
- [ ] P20 Are EU-2030 scenarios framed as conditional counterfactuals, not policy-effect claims?
- [ ] P21 Are COVID-19, new agents, and breakpoint/system changes handled?
- [ ] P22 Is the biological rationale (fitness cost, persistence, co-/replacement) discussed?
- [ ] P23 Are figures/abbreviations clear and consistent?
