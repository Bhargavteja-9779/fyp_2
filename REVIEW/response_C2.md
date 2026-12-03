# Response to review cycle 2 (R14–R18, R21; manuscript v6)

New post hoc analyses: Amendments A7 (protocol bootstrap interval restored; weighting × differencing; window ×
weights; effective clusters; K. pneumoniae exclusions; coverage; composition), A8 (testing intensity, reverse
dependence, dynamic model, β* variants, minimum detectable effects, specification-curve permutation) and A9
(corrected reconciliation; logged test access). Each amendment was committed and pushed before its code was written
and run (commits d5eef21, 1cd9256, ab2c632). Results: results/runs/a7–a9; Tables 3, S2, S4.

Headline changes: the primary β_cum interval is the protocol's bootstrap interval; the claim that difference
estimators cannot exclude β* is withdrawn — inverse-variance weighted differences exclude it, only unweighted
differences do not (MRSA); the negative estimates are reported as fragile (permutation p 0.39 / 0.06); the
K. pneumoniae verdict is "uninformative" (G* 4.7; depends on Italy/Greece); vote counts over 20 specifications and
P(β_cum ≥ β*) removed from the abstract.

| Issue | Action | Where | Proposed status |
|---|---|---|---|
| R14-1 | Author-only placeholders remain (names, affiliations, CRediT, funding, COI, word count at submission) | title page; statements | human_required |
| R14-2 | Data availability states ESAC values are transcribed from machine-readable report tables with source columns; Zenodo deposit is a human item | Data availability | partially fixed (human: DOI) |
| R14-3 | "pre-registered" → "protocol-specified (repository-committed, not externally registered)"; "locked" → "held-out" throughout manuscript, tables, figure 1, checklist | all | fixed |
| R14-4 | Exact model names/versions and checklist completion are author items; disclosure in Methods 2.1 and AI statement reworded | §2.1; AI statement | human_required |
| R14-5 | Methods state GLASS is an exploratory comparison and which analyses validate what; cover-letter scope statement at packaging (Part K) | §2.5, §2.7 | partially fixed (cover letter in K) |
| R14-6 | Checklist synchronised to v6 title; abstract now names design (ecological panel) and data (EARS-Net, ESAC-Net); page/line numbers at submission | checklist; abstract | fixed |
| R14-7 | TRIPOD+AI non-applicability justified (population time-series comparison, not an individual prediction model) | §2.5 | justified |
| R14-8 | Duplicate ethics sentence removed from 2.11; ethics statement completion is an author item | §2.11; Ethics | partially fixed (human) |
| R14-9 | Similarity re-run on v6 (max shared 12-grams 0); external Crossref Similarity Check is run by the journal/authors | REVIEW/similarity_report.md | partially fixed (human) |
| R14-10 | Abstract cut to headline findings; forecasting and GLASS kept because they are protocol-specified (removing them would be selective reporting) and labelled exploratory | Abstract; §2.7 | justified |
| R14-11 | "simulated peer review" → "AI-assisted self-critique … not journal peer review" in Methods and AI statement | §2.1; AI statement | fixed |
| R14-12 | Table captions block added to the manuscript; figure widths ≤ 180 mm already | Table captions | fixed |
| R14-13 | Holm 1979 and Council Recommendation remain needs_human_check (no DOI) | checklist | human_required |
| R14-14 | Frontiers accepts British or American English if consistent; abbreviations in the abstract expanded (EARS-Net, ESAC-Net, MRSA) | Abstract | justified |
| R15-1 | Reconciliation rebuilt from the published log–log model (A9; EU countries, 2013–2023, without their covariates); text describes their model correctly | §2.9; §3.2; Table S2 | fixed |
| R15-2 | Toprak Tuncer 2026 3GC-R E. coli panel cited and discussed (positive J01DD association; total-care data) | §1; §4 | fixed |
| R15-3 | "disagree even on the sign" removed; text says published panels are positive and our protocol model negative | §1 | fixed |
| R15-4 | Waterlow 2025 cited; contribution narrowed to the required within-country coefficient (proportion scale translated to incidence) | §1 | fixed |
| R15-5 | β* defined explicitly as the contribution of a cut relative to no cut, not a business-as-usual projection; limitation stated | §2.6; §4 | fixed (limitation) |
| R15-6 | JIACRA IV cited and contrasted | §1; §4 | fixed |
| R15-7 | Rahman & Hollis 2023 described as humans and food-producing animals; removed from MRSA and rise/fall claims | §1 | fixed |
| R15-8 | Dashboard total-care values for community-only reporters are not machine-readable to us; stated in §2.9 and Discussion; 23-country community analysis and add-one-in (A7.7) reported | §2.9; §3.2; §4 | limitation_accepted |
| R15-9 | Asymmetry credited to Rahman et al. 2023 in §1; spatial spillover (SLX) not added — beyond the target question; stated | §1 | justified |
| R15-10 | Bell et al. described as a systematic review of mainly individual-level studies | §1 | fixed |
| R15-11 | Discussion adds that all resistance incidences including MRSA rose 2024→2025 (Giske 2026) | §4 | fixed |
| R15-12 | McSorley correction cited | §1 | fixed |
| R15-13 | Not added: travel paper had no Crossref record; GLASS AMC–AMR (Ajulo 2024) cross-sectional, not needed for the comparison | — | justified |
| R16-1 | "rules out" removed; conclusion = no support; "inconsistent with" only conditional on the association reflecting a cut; lead placebo + reverse-dependence test (A8.2) reported | Abstract; §3.3; §4; §5 | fixed |
| R16-2 | G* reported (Table 3); CRKP excl. EL / IT / both and informative-country sample (A7.5); "supported/clearly positive" wording removed; CRKP called uninformative; WCR bootstrap not available for binomial GLM (stated in A7) | §3.3; Table 3; S4 | fixed |
| R16-3 | β* with 2017–2019 weights and population weights reported; Italy's share stated | §3.3; Table S4 | fixed |
| R16-4 | Deviation listed in §2.10; bootstrap interval primary (A7.0); Fig 2 caption/legend | §2.10; Table 2–3; Fig 2 | fixed |
| R16-5 | Old estimator-class statements replaced by the A7 2×2 tally, verified against results/a7_specs.csv | §3.3; Table 3 | fixed |
| R16-6 | β* recomputed on long-difference samples (A8.4) | §3.3; Table S4 | fixed |
| R16-7 | Vote counts removed from abstract; tallies descriptive per estimator class; specification-curve permutation test (A8.6) | Abstract; Table 3 | fixed |
| R16-8 | MDE and verdict thresholds reported (A8.5); CRKP called uninformative | §3.3; Table S4 | fixed |
| R16-9 | Abstract leads with protocol H1 verdict; protocol scenario verdicts in Table S3 and §2.6; the number of specifications is given in Methods | Abstract; §2.6 | fixed |
| R16-10 | "P(β_cum ≥ β*)" renamed "share of bootstrap replicates" and moved to Table S3 | Table S3 | fixed |
| R16-11 | β* with the estimated lag profile (A8.4) | §3.3; Table S4 | fixed |
| R16-12 | Implied change at the largest estimate removed | §3.3; Table 3 | fixed |
| R16-13 | Information-based influence addressed by weight cap (A7.6), G*, and CRKP exclusions; top-3-by-N analysis retained as protocol-era check | Table S4 | justified |
| R16-14 | Wording softened: ranges carry no sampling uncertainty; tuned comparison inconclusive; 2022–2024 comparison added | §3.5 | fixed |
| R16-15 | Permutation reassigns whole series and keeps overlapping years; non-exchangeability acknowledged implicitly by using it only as a descriptive check | §3.2 | justified |
| R16-16 | Holm p stated as two-sided; estimates in opposite direction to H1 | §2.4; §3.2 | fixed |
| R17-1 | Weight cap 1 000 and drop-after-two-fold-change sensitivity (A7.6); β* with 2017–2019 weights; the countries with two-fold isolate-count changes are listed in results/runs/a7 (drop_steps) | Table S4 | fixed |
| R17-2 | Included vs excluded comparison (2019); policy statements limited to the 20 countries; community 23-country and add-one-in analyses | §3.2; §4 | fixed |
| R17-3 | Start 2010/2012 × weights reported (A7.3); E. coli negative sign described as fragile; the verdict (below β*) holds in all window × weight cells except unweighted 2012 | §3.2; Table S4 | fixed |
| R17-4 | No open compilation of EUCAST adoption year by country and pathogen; limitation stated | §4 | limitation_accepted |
| R17-5 | data/INFORMATION_FLOWS.md lists each real information flow with impact and mitigation | data/ | fixed |
| R17-6 | 2022–2024-only nested comparison reported; text states the forecast test cannot test an EU-wide cut because year effects absorb common changes | §3.5 | fixed |
| R17-7 | GLASS renamed "exploratory comparison"; "not replicated" → "not seen in this different setting" | §2.7; §3.6 | fixed |
| R17-8 | MDE and verdict thresholds (A8.5); conclusion phrased as absence of support | §3.3 | fixed |
| R17-9 | CRKP verdict reported under exclusions; headline now "uninformative" | §3.3; Abstract | fixed |
| R17-10 | Per-year MAE would re-read test outcomes for a secondary forecasting question; 2022–2024 comparison and pandemic caveat given instead | §3.5; §4 | justified |
| R17-11 | Deduplication stated as per the EARS-Net protocol and not verifiable from aggregates | §2.2 | justified |
| R17-12 | Splice figures computed in run_all.py exp_a5 (A5.4) from data/derived/esac_consumption_long.csv; results/runs/a5 | §2.2 | justified |
| R17-13 | Newest vintage retained; older vintages used only for agreement checks; splice noted as limitation | §2.2; §4 | limitation_accepted |
| R18-1 | Weighted first/3-year/5-year differences added (A7.2); 2×2 tally; the levels-vs-differences claim withdrawn | Table 3; §3.3; Abstract | fixed |
| R18-2 | Target-weight estimation (fe_tw) and G* reported; random-coefficient model not run (reason in A7) | Table S4; Table 3 | partially fixed (justified) |
| R18-3 | Start year × weight scheme (A7.3) | Table S4 | fixed |
| R18-4 | Community exposure on primary rows and add-one-in (A7.7); Spain alone moves MRSA to zero | §3.2; Table S4 | fixed |
| R18-5 | CRKP exclusions, informative countries, G*; 77% removed from abstract | §3.3; Abstract | fixed |
| R18-6 | 2022–2024 nested comparison reported; the forecast test's scope stated | §3.5 | fixed |
| R18-7 | β* variants (lag profile, samples, weights, immediate, equal) reported; the verdicts are unchanged across them | §3.3; Table S4 | fixed |
| R18-8 | Start-2012 single-vintage window reported (A7.3) | Table S4 | fixed |
| R18-9 | Testing-intensity covariate (A8.1) | §3.2; Table S4 | fixed |
| R18-10 | Dynamic model with long-run coefficient (A8.3); GMM not used (20 clusters) | Table S4 | fixed |
| R18-11 | Joint multi-class models not run (fewer countries; collinear with total; A8) — class analyses stay exploratory | §3.4 | justified |
| R18-12 | Vote counts removed from the abstract; permutation test added | Table 3 | fixed |
| R18-13 | Reverse-dependence regression (A8.2): no association | §3.2; Table S4 | fixed |
| R21-1 | Deviation disclosed in §2.10; protocol bootstrap interval primary; CRKP bootstrap interval in abstract | §2.10; Abstract; Tables 2–3 | fixed |
| R21-2 | Protocol Wald asymmetry tests reported (raw and Holm) | Table 2; §3.2 | fixed |
| R21-3 | §2.10 states that log commits refer to HEAD at run time; Fig 5/S1 descriptive use stated | §2.10 | fixed |
| R21-4 | External time-stamping (OSF/Zenodo) and approval record are author items; agent-written protocol disclosed | checklist | human_required |
| R21-5 | Licence sentence per source in §2.11; WHO terms confirmation remains an author item | §2.11; checklist | partially fixed (human) |
| R21-6 | [6] Giske claim corrected; [14] Rahman & Hollis described correctly; [23] Jeffrey reworded to match the abstract | §1; §4 | fixed |
| R21-7 | Similarity re-run on v6; external service at submission | similarity_report.md | partially fixed (human) |
| R21-8 | Tuning grids deviation listed in §2.10 | §2.10 | fixed |
| R21-9 | Unused ResistanceMap probe script deleted; ethics completion is an author item | scripts/probe; FEASIBILITY.md | partially fixed (human) |
