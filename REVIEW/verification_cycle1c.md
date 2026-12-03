# Verification cycle 1c

R03-9: open - Only relabelled weakly identified/exploratory (Sec 2.4); no within-country correlation/VIF of xpos/xneg and no first-difference asymmetric model were run; beta+/beta- still tabulated
R06-4: limitation_accepted - Sec 2.3 gives 46% population coverage; title/abstract/conclusions say 20 countries; Sec 4: "several of the largest are not included ... results may not hold for the EU as a whole"
R06-5: open - No concentrated-cut scenario run and no sentence on heterogeneity of who cuts in Sec 2.6/4 (response claims a limitation is stated; it is not)
R06-8: closed - Fig S1 plus Sec 3.3 paragraph give realised 2019-2024 changes for all three targets and consumption (8 of 27 fell, 1 by >=20%)
R06-9: closed - Labelled scatter Fig S1 for all three targets; Spearman reported for MRSA
R06-14: closed - Sec 3.5 and abstract reworded to "did not improve forecasts relative to simple extrapolation"; pandemic/retrospective-data caveat in Sec 4
R07-9: closed - A5.5 run: 4 of 20 countries fell >=20%; stated in Sec 3.3 and Sec 4 as edge of support
R05-2: limitation_accepted - Long differences run and reported with CIs (Sec 3.2); Sec 4: "limited power, and some specifications could not exclude the required coefficients"; not added to multiverse but disclosed
R05-6: closed - Flags present in esac_exposure_machine.csv; A5.3 exclusion of EL, LU, PT, FI, IT run and reported (Sec 2.8, 3.2)
R05-12: closed - Vintages described in Sec 2.2; overlap agreement quantified (104 country-years, median 0.0%, max 6.2%; exposure_crosscheck.csv)
R05-13: justified - Oracle year effects would use test outcomes and are not policy-relevant; shared-setting nested comparison (15 settings) isolates consumption; year-effect extrapolation disclosed Sec 2.5
R04-5: closed - Dev-only contiguity rule run (CY re-included, no change), Sec 2.3 list accurate, 46% coverage stated
R04-11: open - Fig 5 still median/IQR over a changing country set (years with >=10 countries); no balanced subset or country lines. (Fig 1 label and Table 1 per-pair counts are fixed)
R04-12: open - GLASS filters (drop 0/100, eligibility over holdout years) disclosed but unchanged, and the weighting difference vs EU model is not described in Sec 2.7
R04-14: open - 13 tests now, but no forecast no-leakage test (shuffled test R/N leaves predictions unchanged), no t/z inference or multiverse-count or M4/collect_results test
R10-1: closed - Abstract Results opens with H1 not supported; beta* labelled as added after main results; Sec 3.2 leads with H1
R10-2: closed - Sec 3.5 leads with protocol rule (no gain); nested comparison labelled post hoc with CI incl. zero; abstract no longer says improved
R10-3: closed - Symmetric P(reachable) 0.00/0.00/0.77 and "inconclusive/not determinable" wording in abstract, Sec 3.3, Sec 5
R10-4: limitation_accepted - Sec 4: "primary model identifies the association from country-specific deviations, whereas the targets imply an EU-wide cut"; no-year-effects model; within-country stated in abstract
R10-5: closed - Sec 3.6 states EU negatives "not replicated", difference reported as GLASS minus EU; non-comparability stated in 2.7; caption aligned
R10-6: closed - Sec 3.3 and Table 3 lead with 16 total-consumption specifications; all-spec counts only in Fig 3
R10-7: closed - Abstract defines required coefficient in a clause and states negative estimates in Results
R10-8: closed - Residual lag-1 correlation (0.55/0.52/0.42) reported in Sec 3.2 with clustering as remedy (metrics a4.autocorr)
R10-9: closed - beta* bootstrap CI and P(beta_cum>=beta*) in Table 3 (a4.bstar_boot); direction of incidence assumption in Sec 4
R10-10: closed - Title/abstract say 20 countries; 46% population coverage in 2.3 and 4 (isolate share not given, population share accepted)
R10-11: closed - Sec 3.3 descriptive block labelled "descriptive analyses, post hoc"; full-period refit removed from Results
R10-12: human_required - Authors, affiliations, ethics, funding, COI, repository URL and AI model string remain placeholders
R10-13: closed - Table 3 reduced to 7 columns; alternatives in Table S3
R10-14: closed - Limitations split in two paragraphs; policy sentence hedged ("should not be counted on")
R09-1: closed - Title now 17 words and neutral
R09-2: closed - Abstract says no improvement relative to simple extrapolation; Fig 4 colours GB as consumption model; Table 4 footnote states GB uses consumption
R09-3: closed - JIACRA citation removed; travel/food-chain sentence is hedged ("plausible contributors")
R09-4: closed - Replaced by Lim 2021 and Laupland 2018 on culturing rate; claim now generic
R09-5: closed - Intro attributes >100-country/deaths to [21] only; [22] for regional sales analysis
R09-6: closed - Intro cites [23] for no forecast gain and [24] for usage as ML input
R09-7: closed - Clonal-spread claim uncited and hedged ("may also matter")
R09-8: open - Discussion still cites [13,14] for smaller responses to falls in use (only [13] analyses asymmetry) and [19,20] for MRSA class restriction
R09-9: closed - Intro and Sec 4 state 2025 status (MRSA target reached, Gram-negatives moving away) and its implication
R09-10: open - Results are question-led, but Sec 3.2 para 2 still holds ~25 sensitivity numbers (Cyprus, top-3, 23-country, long-diff, placebo) not moved to a table; manuscript 6942 words vs ~6000 cap
R09-11: closed - Table 3 split to 7 columns with footnote defining each quantity; alternatives in S3
R09-12: closed - Single verdict vocabulary in main text; coherent/incoherent only in Table S3; resistant proportion defined
R09-13: closed - Sec 2.2/2.3: first isolate per patient per year; S-increased-exposure not counted resistant
R09-14: closed - Fig 1 shows 30 to 20 countries with excluded list; per-combination dev/test counts in Table 1; reasons in Sec 2.3
R09-15: open - Fig 4 x-axes still differ between panels and show no uncertainty; Fig 3 CI bars still very pale; Fig 2 legend overlaps data. (Widths <=180 mm, RGB, panel letters, mathtext verified)
R09-16: closed - Table 2 footnote states lags/samples/class; Table 4 footnote explains identical persistence/ES rows; post hoc rows labelled
R09-17: open - Abstract still says "pre-registered hypothesis" though 2.1 says not externally registered, and still carries ~25 numbers (cap 12)
R09-18: open - Fig 5 cited in Sec 3.1 before Figs 2-4 (figure order); word-count and author placeholders remain (human)
R09-19: human_required - Page/line numbers and funding statement can only be completed by authors at submission
R09-20: open - style_lint still warns (robust x1, significant x1) and 5 sentences exceed 60 words (Sec 2.8, 3.3); sentence SD rose to 18.7
R08-1: closed - README.md present with setup, ordered commands, runtimes, data table (note: README still quotes an older title)
R08-2: closed - Release-run GLASS rows archived in data/derived/glass_panel_used.csv with loader fallback; revised-source mismatch documented
R08-3: closed - get_data makedirs raw subdirs; GDP/population checksums recorded
R08-4: closed - quick runs to results/quick_runs/ (gitignored); README labels smoke test; make full target
R08-5: human_required - Zenodo/DOI deposit of raw snapshots is an author action; derived tables archived in Git
R08-6: justified - egg-info untracked/ignored; docx zip and verification timestamps legitimately differ
R08-7: closed - make -n all expands collect, tables, figures, manuscript, check
R08-8: justified - Append to access log on locked-step re-run is intended audit behaviour; documented in README
