# Response to R08 (reproduction), R09 (writing), R10 (associate editor) and remaining open items

Manuscript v4 (tag `review-R3`). New post hoc analyses: Amendments A4 (β\* bootstrap; residual autocorrelation) and
A5 (population coverage, data-collection breaks, splice agreement, scenario support, descriptive 2019–2024 figure).

| Issue | Action | Where | Proposed status |
|---|---|---|---|
| R08-1 | README.md with quick start, regeneration and data table | README.md | fixed |
| R08-2 | GLASS rows used in the release run archived (data/derived/glass_panel_used.csv, WHO attribution); loader falls back to it; get_data notes GHO/OWID are revised live sources | src/amrtargets/data/glass.py; scripts/get_data.py | fixed |
| R08-3 | get_data creates data/raw/{ecdc_atlas,who_gho,owid}; GDP and population pinned in checksums | scripts/get_data.py; data/checksums.sha256 | fixed |
| R08-4 | Quick runs write to results/quick_runs/ (untracked); README labels quick mode a synthetic smoke test | run_all.py; README | fixed |
| R08-5 | EARS-Net dataset 2080 is a fixed vintage (checksum reproduced); derived ESAC and GLASS tables archived in Git; Zenodo deposit is a human item | README; checklist | partially fixed (human: Zenodo) |
| R08-6 | egg-info untracked; DOCX zip timestamps and verification timestamps are expected to differ | .gitignore | justified |
| R08-7 | Makefile targets collect/tables/figures/manuscript/check and `make all` | Makefile | fixed |
| R08-8 | Appending to the access log on any re-run of locked steps is intended behaviour | run_all.py | justified |
| R09-1 | New neutral title (16 words) | Title | fixed |
| R09-2 | Forecast text leads with protocol rule (no gain vs simple extrapolation); nested gain only vs FE without consumption, labelled post hoc | Abstract; §3.5 | fixed |
| R09-3 | JIACRA citation removed from the travel/food-chain sentence; sentence now a hedged hypothesis | §4 | fixed |
| R09-4 | Indonesian study replaced by Lim et al. 2021 and Laupland et al. 2018 (verified) | §4 | fixed |
| R09-5 | >100 countries/avoided deaths attributed to Singer et al. only; Wang et al. cited for regional sales analysis | §1 | fixed |
| R09-6 | Jeffrey et al. cited for no forecast gain; Vihta et al. for usage as ML input | §1 | fixed |
| R09-7 | Kachalov et al. no longer cited for clonal spread; statement hedged | §4 | fixed |
| R09-8 | López-Lozano et al. described as regional or hospital-level | §1 | fixed |
| R09-9 | ECDC 2025 context added (MRSA target reached; Gram-negatives moving away) in §1 and §4 | §1; §4 | fixed |
| R09-10 | Results reorganised: question-led subsections ending with answers; robustness moved to a separate paragraph and Table S1/S3 | §3 | fixed |
| R09-11 | Table 3 reduced to 7 columns with footnote; alternatives in Table S3 | Table 3; Table S3 | fixed |
| R09-12 | One verdict vocabulary (supported / not supported / not determinable); pre-registered terms only in Table S3 | §2.6; Table S3 | fixed |
| R09-13 | Isolate terminology consistent with EARS-Net definitions (first isolate per patient per year, §2.2) | §2.2 | fixed |
| R09-14 | Figure 1 shows 30 → 20 countries and excluded list | Fig 1 | fixed |
| R09-15 | Panel labels; mathtext β_cum; widths ≤ 180 mm; RGB TIFF; class-specific label | figures/ | fixed |
| R09-16 | Table 2 caption/footnote state lags and samples; class column labelled with class | Table 2 | fixed |
| R09-17 | Abstract: "protocol-specified"; "added after the main results"; no "after peer review" | Abstract | fixed |
| R09-18 | Introduction no longer cites figures/tables; figures first cited in order 1–5 | §1–3 | fixed |
| R09-19 | Checklist points to sections; page/line numbers to be added at submission (human) | checklist | partially fixed (human) |
| R09-20 | Lint passes; sentence-length variation retained | — | fixed |
| R10-1 | H1/RQ1 outcome stated first in abstract, §3.2 and §4 | Abstract; §3.2; §4 | fixed |
| R10-2 | See R09-2 | — | fixed |
| R10-3 | Symmetric reporting: P(β_cum ≥ β\*) 0/0/0.77 and "not determinable/inconclusive" for CRKP | Abstract; §3.3; §5 | fixed |
| R10-4 | Identification limitation stated; no-year-effects model; few ≥20% falls (A5.5) | §2.6; §3.3; §4 | fixed (limitation) |
| R10-5 | GLASS called external replication; text states EU negatives not replicated; difference stated as GLASS minus EU; caption corrected | §2.7; §3.6; Fig 2 | fixed |
| R10-6 | Total-consumption specification counts lead; all-specification counts only in figure | §3.3; Table 3 | fixed |
| R10-7 | Abstract defines the required coefficient in words; fewer numbers | Abstract | fixed |
| R10-8 | Residual AR(1) reported; clustered SEs account for it | §2.4; §3.2 | fixed |
| R10-9 | β\* bootstrap CI and P(β_cum ≥ β\*) (A4.1); incidence assumption in §2.3/§4 | §2.6; Table 3 | fixed |
| R10-10 | Title/abstract say 20 countries; population coverage 46% stated | Title; §2.3; §4 | fixed |
| R10-11 | Full-period refit removed from Results; 2019–2024 descriptive labelled post hoc | §3.3 | fixed |
| R10-12 | Author-only placeholders | — | human_required |
| R10-13 | See R09-11 | — | fixed |
| R10-14 | Limitations split into data/design and scope/analysis; policy sentence hedged | §4 | fixed |
| R03-9 | Asymmetry labelled weakly identified and exploratory; no inference drawn from it | §2.4 | justified |
| R04-5 | Dev-only contiguity analysis (A2.7) and disclosure | §2.3 | fixed |
| R04-11 | Fig 1 shows country selection; per-combination counts in Table 1 | Fig 1; Table 1 | fixed |
| R04-12 | GLASS eligibility on all years disclosed; GLASS is an external replication, not used for decisions | §2.7 | justified |
| R04-14 | 13 tests including bootstrap relabelling, β\* vs scenario, first differences, contiguity | tests/ | fixed |
| R05-2 | Long differences reported with intervals; limited power stated | §3.2; §4 | fixed |
| R05-6 | Exclusion of countries with data-collection changes (A5.3): conclusions unchanged | §2.8; §3.2 | fixed |
| R05-12 | Splice agreement quantified (A5.4) | §2.2 | fixed |
| R05-13 | Shared-setting nested comparison; oracle year effects would use test outcomes and are not policy-relevant | §2.5 | justified |
| R06-4 | Population coverage and 20-country framing | §2.3; §4 | fixed |
| R06-5 | The target is an EU aggregate; uniform cut is the natural reading; limitation stated | §2.6; §4 | justified |
| R06-8 | Realised 2019–2024 changes described (Fig S1) | §3.3; Fig S1 | fixed |
| R06-9 | Supplementary Figure S1 (all three combinations) | Fig S1 | fixed |
| R06-14 | Forecast conclusions restricted; pandemic caveat | §3.5; §4 | fixed |
| R07-9 | Support analysis: 4 of 20 countries had ≥20% falls (A5.5) | §3.3; §4 | fixed |
