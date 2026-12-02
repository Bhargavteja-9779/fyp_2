# DECISIONS
## 2026-12-01T16:14:14Z D-001 Project identity
- Repo name fyp_2 -> N=2, project_id amr_2 (repo is not named amr_N; the trailing integer is used).
## 2026-12-01T16:14:14Z D-002 Network
- Alternatives: work offline (impossible: no literature/data), unrestricted network (too wide).
- Chosen: personal environment with an explicit allow-list of 20 research hosts.
## 2026-12-01T16:14:14Z D-003 Model routing
- Bulk/mechanical work to cheaper subagent models; reviews in fresh subagents; decisions in main session.
## 2026-12-01T16:24:27Z D-004 Target journal = Frontiers in Microbiology
- Alternatives: Front Public Health (3.80), Lancet ID (2.85, weak scope/high risk), IJID (Q1 unconfirmed), ASHE (Q3), IJMI (scope).
- Reason: highest weighted score 4.25; shortest measured median (61 d); Q1 confirmed by publisher page; 225 population-level AMR papers in 12 m.
- Risk: microbiology reviewers; mitigate by population-level framing in the AMR section.
## 2026-12-01T16:27:57Z D-005 Target journal changed to Frontiers in Public Health
- Trigger: D.6 guideline extraction found Front Microbiol AMR section "would not consider ... routine antimicrobial susceptibility or epidemiological prevalence studies that do not yield new biological insight" and "Computational predictions alone, without experimental validation, are not considered". Part B2 rules out the molecular insight that section wants.
- Front PH IDEP section explicitly invites population-level AMR, One Health AMR, and statistical/ML surveillance methods. Rescored: Front PH 4.10 > ASHE 3.40 (fails Q1) > Front Microbiol 3.05.
- Constraint flags: median 70 d meets <=90 but not the <=60 preference. Frontiers-wide policy requires independent validation for computational studies of public data -> design must include an independent external dataset.
## 2026-12-02 D-006 Title (H.2)
Scored 1–5 on: states finding/question (F), non-specialist clarity (C), search terms (S: antimicrobial/antibiotic
resistance, consumption, EU targets), specificity (P), no hype (H), within ~10–20 words (L). Total /30.
| # | Candidate | F | C | S | P | H | L | Tot |
|---|---|---|---|---|---|---|---|---|
| 1 | Would cutting antibiotic consumption deliver the EU 2030 resistance targets? A country-panel analysis of European surveillance data | 5 | 5 | 5 | 4 | 5 | 5 | 29 |
| 2 | Antibiotic consumption targets and antimicrobial resistance targets in the European Union: a coherence test with 2005–2024 surveillance data | 4 | 4 | 5 | 5 | 5 | 4 | 27 |
| 3 | Within-country changes in antibiotic consumption do not track the EU's target resistant bloodstream infections | 5 | 4 | 4 | 4 | 4 | 5 | 26 |
| 4 | Are the EU 2030 antimicrobial consumption and resistance targets coherent? | 4 | 5 | 4 | 3 | 5 | 5 | 26 |
| 5 | Total antibiotic use is a weak lever for the EU 2030 resistance targets: evidence from 30 European countries | 5 | 4 | 4 | 4 | 3 | 4 | 24 |
| 6 | Linking the EU antibiotic consumption target to resistant bloodstream infection targets: panel models with locked out-of-sample validation | 3 | 3 | 4 | 5 | 5 | 3 | 23 |
| 7 | Does less antibiotic use mean fewer resistant bloodstream infections in Europe? | 4 | 5 | 3 | 2 | 5 | 5 | 24 |
| 8 | Consumption-matched, not total, antibiotic use tracks carbapenem resistance in Europe | 4 | 3 | 3 | 4 | 4 | 5 | 23 |
| 9 | From consumption to resistance: testing the coherence of EU 2030 AMR targets | 3 | 3 | 4 | 3 | 4 | 5 | 22 |
| 10 | Antibiotic consumption and resistance in European bloodstream infections, 2005–2024: implications for the 2030 targets | 3 | 4 | 5 | 4 | 5 | 4 | 25 |
| 11 | Can a 20% cut in antibiotic use meet Europe's resistance goals? | 4 | 5 | 3 | 3 | 4 | 5 | 24 |
| 12 | Paired EU targets for antibiotic use and resistance: an empirical consistency check | 3 | 3 | 4 | 3 | 5 | 5 | 23 |
| 13 | National antibiotic consumption and MRSA, cephalosporin-resistant E. coli and carbapenem-resistant K. pneumoniae in Europe | 2 | 3 | 5 | 5 | 5 | 3 | 23 |
| 14 | Testing whether EU antibiotic consumption targets imply its resistance targets: a pre-registered panel study | 4 | 3 | 4 | 4 | 5 | 4 | 24 |
| 15 | Resistance does not follow total antibiotic consumption within European countries | 4 | 4 | 3 | 3 | 4 | 5 | 23 |
| 16 | Antimicrobial resistance targets need more than consumption targets: European evidence | 4 | 4 | 4 | 2 | 3 | 5 | 22 |
| 17 | Ecological panel evidence on the EU 2030 antimicrobial resistance targets | 2 | 3 | 4 | 3 | 5 | 5 | 22 |
| 18 | How much would reducing antibiotic use reduce resistant infections in Europe by 2030? | 4 | 5 | 3 | 3 | 5 | 5 | 25 |
| 19 | Within-country associations of antibiotic consumption with resistance, 2005–2024, and the EU targets | 3 | 3 | 4 | 4 | 5 | 4 | 23 |
| 20 | Consumption-based forecasts of antimicrobial resistance fail out of sample in Europe | 4 | 3 | 4 | 4 | 4 | 5 | 24 |
| 21 | A pre-registered test of the EU's antibiotic consumption and resistance targets | 3 | 4 | 4 | 3 | 5 | 5 | 24 |
| 22 | Antibiotic use, resistant bloodstream infections and the EU 2030 targets: a country-panel study | 3 | 4 | 5 | 4 | 5 | 5 | 26 |
| 23 | Do EU antibiotic stewardship targets add up? | 3 | 4 | 2 | 1 | 4 | 5 | 19 |
| 24 | Beyond total consumption: class-specific antibiotic use and carbapenem resistance in Europe | 3 | 3 | 3 | 4 | 5 | 5 | 23 |
| 25 | Would meeting the EU antibiotic consumption target reduce MRSA and resistant Gram-negative bloodstream infections? | 4 | 4 | 4 | 4 | 5 | 4 | 25 |
Top 5: #1 (29), #2 (27), #3, #4, #22 (26). Chosen: #1 (question-led, contains search terms, design named,
no overclaim). Running title: "EU antibiotic consumption and resistance targets".
## 2026-12-02T08:28:21Z D-007 Novelty iteration v2 (E.6.5) after review cycle 1 (R0–R3)
Diagnosis: primary EU estimates are computationally correct (reproduced by R3) but specification-fragile (MRSA sign
flips under first differences; null with country trends; class-matched CRKP not supported on a common sample);
'incoherent' verdict follows mechanically from β_cum<0; forecast comparison selected models on test MAE; opposite-sign
prior panels (Toprak Tuncer 2026; Rahman 2023) not reconciled; Jeffrey 2020 already showed consumption does not
improve European resistance forecasts.
Upgrades considered (each passes B2):
 1. Required-coefficient test: β* each target needs from a −20% cut, compared with estimates (chosen).
 2. Specification multiverse (estimator × exposure × lag × sample) with share of specifications supporting β ≥ β* (chosen).
 3. Step-by-step reconciliation with Toprak Tuncer 2026 specification on our data (chosen).
 4. Nested forecast comparison M5/M6 vs M3, full test and 2022–2024 subset (chosen; uses released predictions only).
 5. Pre-registered analyses not yet run: total-care exclusion, CRKP excluding 2019+, full-period scenario refit (S3),
    population weights, GLASS–EU difference CI; t(G−1) reference distribution (chosen).
 6. Beta-binomial / observation-level random-effect model (deferred: not available in pinned software; unweighted and
    first-difference estimators bracket the weighting concern).
 7. Abandon topic (rejected: the fragility itself answers the pre-registered target-coherence question and is
    decision-relevant).
Reframing: from "consumption target is incoherent with resistance targets" to "routine surveillance does not provide
evidence that the consumption target will deliver the resistance targets: the required coefficients lie outside or at
the edge of what the data support, and the sign of the association depends on defensible specification choices".
