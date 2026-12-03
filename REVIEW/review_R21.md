# Review R21 (round C2): integrity, ethics and biosafety audit

## Summary
The paper tests, in 20 EU/EEA countries, whether the within-country association between antibiotic consumption and resistance is large enough for the 2030 consumption target to deliver the MRSA, 3GC-R E. coli and carbapenem-resistant K. pneumoniae targets, and finds the pre-registered positive association absent for the first two. Most analyses are post hoc and are labelled as such, and v5 added much of the integrity disclosure earlier reviewers asked for. My audit finds that disclosure is largely honest, with one undisclosed change to the pre-specified inference rule and some selective reporting.

## Checks performed
- Access log vs Methods 2.10 vs git: 8 log rows, matching "eight entries". Amendment commit times match the paper's claims (A1 08:28, A2 18:26:49, A3 18:33:01 precede runs; A4-A6 and A1.6/A2.7-9 committed with results). Log hashes do not point to code that contained the analyses (R21-3).
- Seeds: 20261201/02/04 match the protocol and amendments; 20261203 (run_all.py:144) is disclosed. M4 seeds disclosed.
- Pre-registered analyses vs paper: sensitivity, leads, permutation, LOO, class-specific, scenario verdicts (Table S3) present. Missing or relabelled: asymmetry Wald/Holm test (R21-2). Primary inference rule changed without disclosure (R21-1).
- Citations: 14 DOIs checked against Crossref, all correct; claim-level mismatches for [6], [14], [23] (R21-6).
- Licences, committed content: R21-5, R21-9. No credentials, individual-level data or large raw files committed. Small-cell risk negligible.
- Biosafety (Part B2): clean; species-level phenotype proportions only.
- AI statement: broadly accurate about use, but placeholders remain and human oversight is unevidenced (R21-4).

## Issues
1. FATAL (R21-1) Pre-registered "bootstrap CI primary" rule dropped silently; CRKP bootstrap CI -6.55 to 9.90 vs reported -0.97 to 7.51.
2. MAJOR (R21-2) Pre-registered asymmetry test not reported and relabelled exploratory.
3. MODERATE (R21-3) Access-log commit hashes do not identify the code that ran; failed runs and Fig 5/S1 test-period uses not evidenced or logged.
4. MODERATE (R21-4) Agent-only commit record; model names unfilled; external timestamp absent.
5. MODERATE (R21-5) WHO data redistributed under MIT without confirmed terms; no WHO/OWID licence statement.
6. MODERATE (R21-6) Citation claims for [6], [14], [23] exceed their sources.
7. MINOR (R21-7) Stale, abstract-only similarity report.
8. MINOR (R21-8) Unequal tuning budgets not listed as a deviation.
9. MINOR (R21-9) Ethics placeholder; unused scraper script.

## Scores (1-10)
Novelty 6; rigour 5; statistics 5; reproducibility 6; clarity 7; journal fit 7.

## Recommendation
Major revision, conditional on resolving R21-1 (FATAL until the deviation is disclosed and bootstrap-based verdicts are shown).
