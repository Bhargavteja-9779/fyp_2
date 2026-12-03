# STROBE (ecological/cross-sectional elements) + RECORD checklist

Manuscript: "Antibiotic consumption–resistance associations in 20 European countries are weaker than the EU 2030
MRSA and cephalosporin-resistant Escherichia coli targets require: a country-panel study" (version v3). Section numbers refer to the manuscript. STROBE items are numbered 1–22; RECORD
extension items carry the prefix "RECORD".

| Item | Recommendation (short) | Where addressed |
|---|---|---|
| 1a | Indicate design in title or abstract | Title ("country-panel study"); Abstract Methods |
| 1b | Informative, balanced abstract | Abstract |
| RECORD 1.1 | Type of data used named in title/abstract | Abstract (EARS-Net, ESAC-Net, WHO GLASS) |
| RECORD 1.2 | Geographic region and time frame in title/abstract | Abstract (EU/EEA; 2005–2019 development, 2020–2024 test) |
| RECORD 1.3 | Linkage between databases stated | Abstract ("We linked …") |
| 2 | Background/rationale | §1 paragraphs 1–2 |
| 3 | Objectives/hypotheses | §1 paragraph 4; protocol (experiments/PREREGISTRATION.md §1–2) |
| 4 | Study design early in paper | §2.1 |
| 5 | Setting, locations, periods | §2.2–2.3 |
| 6a | Eligibility criteria (here: country-years, series) | §2.3 |
| RECORD 6.1 | Methods of population selection (codes/algorithms) | §2.2–2.3 (EARS-Net isolate definition; inclusion thresholds); data/LEAKAGE_AUDIT.md |
| RECORD 6.2 | Validation studies of codes/algorithms | §2.2 (cross-check of transcribed vs machine-readable consumption); data/derived/ESAC_EXTRACTION_REPORT.md |
| RECORD 6.3 | Linkage methods | §2.2 (country code × year merge); src/amrtargets/preprocessing/panel.py |
| 7 | Define outcomes, exposures, confounders, effect modifiers | §2.3–2.4, §2.8 |
| RECORD 7.1 | Codes/algorithms for exposures/outcomes | §2.2 (ATC J01 and class codes; EARS-Net R category) |
| 8 | Data sources/measurement | §2.2; data/DATASETS.md |
| 9 | Efforts to address bias | §2.3 (fixed effects), §2.8 (sensitivity, placebo), §4 limitations |
| 10 | Study size | §3.1, Table 1, Figure 1 |
| 11 | Quantitative variables | §2.4 (log consumption, lags) |
| 12a | Statistical methods incl. confounding | §2.4–2.8 |
| 12b | Subgroups and interactions | §2.4 (asymmetry), §2.8 (class-matched, sector) |
| 12c | Missing data | §2.3 (complete-case; no imputation); protocol §10 |
| 12d | Sampling strategy (survey) | Not applicable (surveillance; noted in §4) |
| 12e | Sensitivity analyses | §2.6 (β* variants), §2.8 (pre-registered and post hoc incl. multiverse), §2.9; Table 3; Figure 3; Supplementary Tables S1–S2 |
| RECORD 12.1 | Extent of investigator access to database population | §2.2 (public aggregated data; full access) |
| RECORD 12.2 | Data cleaning methods | §2.2–2.3; data/derived/ESAC_EXTRACTION_REPORT.md |
| RECORD 12.3 | Linkage methods and quality | §2.2; Figure 1 (records retained at linkage) |
| 13a | Numbers at each stage | Figure 1 |
| 13b | Reasons for non-participation | Figure 1 (exclusion steps) |
| 13c | Flow diagram | Figure 1 |
| RECORD 13.1 | Selection of persons/records with flow diagram | Figure 1 |
| 14a | Descriptive data | §3.1, Table 1, Figure 5 |
| 14b | Missing data per variable | Figure 1; data/LEAKAGE_AUDIT.md |
| 15 | Outcome data | Table 1 |
| 16a | Unadjusted and adjusted estimates with precision | Table 2, Figure 2, §3.2 |
| 16b | Category boundaries | Not applicable (continuous exposure) |
| 16c | Translate relative risk into absolute | §3.3, Table 3 (implied change in resistant BSI incidence) |
| 17 | Other analyses | §3.3–3.6, Supplementary Tables S1–S2 |
| 18 | Key results | §4 paragraph 1 |
| 19 | Limitations | §4 limitations paragraph |
| RECORD 19.1 | Implications of using data not created for the question | §4 limitations (surveillance coverage, blood-culture practice, consumption data sources) |
| 20 | Interpretation | §4 |
| 21 | Generalisability | §3.6, §4 (results limited to 20 countries) |
| 22 | Funding | Funding statement |
| RECORD 22.1 | Access to protocol, raw data, code | Data availability, Code availability statements; protocol in repository |
