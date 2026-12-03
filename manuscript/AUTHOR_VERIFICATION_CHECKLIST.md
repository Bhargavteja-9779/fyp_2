# Author verification checklist (must be completed by the human authors before submission)

The analyses, code and draft were produced with substantial assistance from an AI system (see Generative AI
statement). The human authors are fully accountable. Tick each item yourself.

## Journal and policy
- [ ] Confirm on Clarivate JCR (login) that Frontiers in Public Health is Q1 in the latest JCR edition (we used the
      publisher's impact page: JIF 2025 = 4.1, "Q1"); confirm it is not on hold or suppressed.
- [ ] Read the current Frontiers author guidelines and the section scope; confirm Original Research fits.
- [ ] Confirm the APC (CHF 3,150 for A-type articles at the time of checking) and any waiver eligibility.
- [ ] Complete the generative-AI statement with the exact tool name, version, model and provider; decide whether to
      upload prompts/outputs as supplementary files (Frontiers encourages this).

## Data and licences
- [ ] Re-download EARS-Net (scripts/get_data.py) and confirm checksums; read the ECDC copyright notice (CC BY 4.0).
- [ ] Spot-check at least 20 ESAC-Net consumption values in data/derived/esac_exposure_machine.csv against the ECDC
      report tables (source file/page columns are provided).
- [ ] Confirm WHO GHO terms permit the use made of GLASS indicators and the archived subset data/derived/glass_panel_used.csv
      (or remove it before public release and rely on get_data.py).
- [ ] Note that per-country EARS-Net counts appear in results/runs/*/predictions.csv (ECDC CC BY 4.0; attribution given).
- [ ] The simulated peer reviews in REVIEW/ were produced by AI subagents; decide whether to share them and describe
      them accurately in any cover letter. Several protocol amendments were committed together with their results
      (see experiments/PREREGISTRATION.md timing note); consider depositing the repository on Zenodo/OSF to time-stamp it.
- [ ] Confirm with your institution whether a formal ethics exemption is needed for public aggregated data.

## Numbers and claims
- [ ] Run `python run_all.py --mode quick`, `python -m pytest -q tests`, `python scripts/check_numbers.py`,
      `python scripts/style_lint.py manuscript/manuscript_rendered.md`, `python scripts/verify_state.py`.
- [ ] Read every sentence that states a result and check it against results/metrics.json.
- [ ] Confirm the interpretation of negative associations is not presented as a causal or protective effect.
- [ ] Read the test-access log (results/test_access_log.csv): the pre-registered release run plus logged post hoc
      analyses (8 entries; one retrospective) — confirm this matches Methods 2.10.

## References
- [ ] Check every reference against the source (manuscript/references/verification_manuscript.csv lists Crossref
      checks). Items marked needs_human_check: Holm 1979 (Scand J Stat 6:65–70) and the Council Recommendation
      2023/C 220/01 (Official Journal C 220, 22 June 2023, pp. 1–20) — verify page ranges and wording of targets.
- [ ] Verify the 2019 EU baseline values and target percentages directly in the Official Journal text.

## Authorship and statements
- [ ] Add authors, affiliations, ORCID, CRediT roles, funding, conflicts of interest.
- [ ] Deposit code and derived data on Zenodo (or similar) and insert the DOI in Data/Code availability.
- [ ] Optional: register the protocol retrospectively on OSF, stating its original commit date (git history).
- [ ] Prepare suggested reviewers without conflicts.
