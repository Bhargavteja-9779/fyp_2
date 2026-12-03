# Verification cycle 1d

Independent re-check of 52 open issues against manuscript v5, figures, tables, code and tests (pytest 14 passed; check_numbers 0 unmatched).

Counts over all issues: {'closed': 124, 'human_required': 12, 'limitation_accepted': 13, 'justified': 11, 'open': 21}

| id | status | reason |
|---|---|---|
| R03-9 | open | Asymmetric VIF/first-difference asymmetric analysis not run; response is wording only |
| R06-5 | justified | Target is an EU aggregate; uniform cut is literal reading; limitation stated in 2.6/4 (design judgment, not analysis gap) |
| R04-11 | open | Fig 5 still medians over changing country set (>=10 countries); composition vs trend not addressed; Fig 1 pooled (disclosed in caption) |
| R04-12 | justified | GLASS is external replication not used for decisions; eligibility-on-all-years disclosed in 2.7 |
| R04-14 | closed | 14 tests incl. no-leakage, bootstrap, beta*, FD, contiguity; pytest 14 passed |
| R09-8 | open | [19,20] still cited together for MRSA class restriction and [13,14] together for asymmetry |
| R09-10 | closed | Main text 5908 words (<6000), question-led subsections with answers |
| R09-15 | open | Fig 2 legend overlaps MRSA and says bootstrap CI; Fig 3 CI bars still pale; Fig 3C y-axis clips intervals; fig5 panel letters overlap titles |
| R09-17 | open | Abstract still says "pre-registered hypothesis" and has far more than 12 numbers (336 words) |
| R09-18 | human_required | Author/affiliation/funding/repo placeholders and word count need authors |
| R09-20 | open | Style lint SD of sentence length rose to 18.8; very long sentence in 2.8 post hoc paragraph unsplit |
| R13-1 | open | Abstract does not state gradient-boosting exception for K. pneumoniae; Fig 4 caption lacks decision rule/exploratory label |
| R13-2 | open | Conclusions state "no evidence" but not the negative, specification-dependent sign nor one-sided test |
| R13-3 | open | Fig 2 legend/caption say bootstrap for total EU CIs while abstract/text values are cluster-robust t (figure MRSA CI differs from -3.08 to -0.86) |
| R13-4 | open | Abstract still says "pre-registered hypothesis" without "not externally registered" |
| R13-5 | closed | Abstract Background/Results define required coefficient as what a 20% cut would need |
| R13-6 | open | Alpha level/direction of "not supported" test not in abstract or Fig 3 caption |
| R13-7 | open | No count of countries with CRKP rises or explanation of 2023 median spike in Fig 5D |
| R13-8 | closed | Abstract gives 2005-2019 development and 2020-2024 locked period |
| R13-9 | closed | Fig 1 shows 30->20 countries; caption lists included countries |
| R13-10 | open | FQ-R, J01/J01D, DDD, BSI not expanded in abstract/captions |
| R13-11 | open | Fig 2 legend still sits over MRSA points |
| R13-12 | open | Fig 3C intervals still clipped at y-axis limits, no arrows |
| R13-13 | open | Fig 5 panel letters A and D still overlap titles |
| R11-1 | closed | Reframed to no evidence/estimator-dependent; by-estimator counts in Table 3, abstract, 3.3 |
| R11-2 | limitation_accepted | Abstract leads with pre-registered H1 and labels beta* analyses added after; demotion of pre-registered verdicts disclosed in 2.10, shown in Table S3 |
| R11-3 | closed | Counts and largest estimate restricted to 20 total-consumption specs (Table 3) |
| R11-4 | closed | Assumptions in 2.6/4: Italy weight, population/equal weights, logit curvature, incidence assumption |
| R11-5 | justified | Stated that beta* is target-derived benchmark; forecast limitation in 3.5 |
| R11-6 | open | Abstract still reports 77% for CRKP; not dropped or called uninformative |
| R11-7 | open | Table 3 still shows P=0 / abstract "no replicate"; not reported as <0.002 nor labelled conditional on estimator |
| R11-8 | open | Isolate-weighting dependence of MRSA significance not discussed in 3.2/4 (only unweighted in multiverse) |
| R11-9 | closed | 2.5 quotes rule with CI requirement |
| R11-10 | closed | Testing-intensity bias direction discussed in 4 |
| R11-11 | closed | Title/abstract/conclusions restricted to 20 countries; 46% coverage stated |
| R11-12 | closed | G=20, 19 df stated |
| R11-13 | closed | "quarter" phrase removed |
| R11-14 | closed | Tie reported in 3.5 |
| R11-15 | open | Legend still overlaps MRSA row; interval type labelled bootstrap vs t inconsistent |
| R11-16 | closed | Fig 3 caption states beta* defined for total consumption; markers distinguish specs |
| R11-17 | open | Table S1 has no long-difference (WLS) rows |
| R11-18 | human_required | Placeholders require authors |
| R11-19 | closed | Direction opposite to H1 stated in 3.2 |
| R12-1 | limitation_accepted | 2.1 discloses which amendments preceded analyses; others cannot be verified; labelled post hoc |
| R12-2 | closed | a1/a2/a3 refuse without --release; 2.10 states 8 entries, retrospective row, failed reruns; metrics n_test_evaluations=8 |
| R12-3 | closed | Total-care exclusion, CRKP pre-2019, full refit reported in 3.2 and Table S3 |
| R12-4 | closed | 499-rep/seed 20261203 disclosed in 2.10 |
| R12-5 | human_required | Model names placeholder and human attestation needed; simulated-review disclosure accurate |
| R12-6 | human_required | External time-stamping (OSF/Zenodo) is a human action; limitation disclosed in 2.1 |
| R12-7 | human_required | README/DATASETS wording corrected; WHO redistribution terms need human confirmation |
| R12-8 | closed | Ethics statement gives small-cell rationale |
| R12-9 | closed | 2.10 lists bootstrap, seed, demotion and other deviations |
