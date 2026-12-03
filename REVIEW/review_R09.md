# Review R09: writing, presentation and citation accuracy (Frontiers in Public Health, Infectious Diseases: Epidemiology and Prevention)

## Summary (3 sentences)
The paper links EARS-Net resistance counts with ESAC-Net consumption for 20 EU/EEA countries (2005-2019) and asks whether within-country consumption-resistance associations are large enough for the 2030 consumption target to deliver the MRSA, 3GC-R E. coli and carbapenem-resistant K. pneumoniae targets, using a derived required coefficient beta*, a specification multiverse, a locked 2020-2024 forecast test and a GLASS replication. It concludes that the associations are too weak (or of the wrong sign) for MRSA and probably 3GC-R E. coli, and compatible with a contribution for K. pneumoniae. The writing is dense and carefully hedged, but the title and abstract overstate in places, Results are overloaded with numbers, several figures and tables fall short of journal rules, and a minority of citations do not support the sentences they are attached to.

## Checks performed
- style_lint (`python scripts/style_lint.py manuscript/manuscript_rendered.md`): `words=6611 paragraphs=58 sentences=254 sent_len mean=23.3 sd=17.9`; `WARN 'robust' x1; 'significant' x1`; `0 failures, 1 warnings`.
- Counts I made: title 24 words; abstract 311 words (acceptable); main text Introduction to Conclusions about 5,200 words (6,611 in the lint count including abstract and captions); 5 figures, 4 tables plus S1, S2.
- Figures: all five PNGs viewed; TIFF sizes and modes checked (Figure 2 is 198 mm wide at 300 dpi, all RGBA).
- Author guidelines: abstract structure, keywords (8, within 5-8), figure/table at end, Data and Code statements and AI statement present; open items are placeholders, figure width/mode, figure order, and title length ("do not use long article titles").
- STROBE/RECORD checklist is complete in coverage (items 1-22 and RECORD mapped); see R09-19 for minor gaps.

## Citation spot-check (21 citations looked up via Crossref and PubMed abstracts)
Supported: [6] (title, existence; but see R09-9), [8], [10], [13] (usage-resistance panel, little response to falls), [15] (positive MRSA association, 27 EU countries 2013-2023; note its abstract says the result held in proportional/fractional models), [16] (consumption predicts equilibrium, weak evidence for temporal fluctuations), [18], [19], [21], [25], [38] (MRSA BSI fell, MSSA rose), [39] (MRSA incidence fell while some use rose).
Weak or partial: [23] (Europe 2012-2016 forecasting; cannot confirm the consumption claim), [40] (COVID hospital time series; MRSA result not visible in the abstract).
Mismatches: [41] (R09-3), [42] (R09-4), [22] (R09-5), [24] (R09-6), [17] (R09-7), [20] and [14] (R09-8). DOIs all resolved; no wrong-DOI errors found.

## Numbered issues
See `REVIEW/issues_R09.csv`. Headlines:
1. R09-1 MAJOR: Title is 24 words and overclaims ("weaker" for wrong-sign estimates; covers 2 of 3 targets).
2. R09-2 MAJOR: "consumption improved forecasts" for K. pneumoniae only relative to a weak comparator; Figure 4 colours gradient boosting as consumption-free contrary to Methods.
3. R09-3 MAJOR: [41] does not support the travel/food-chain claim.
4. R09-4 MAJOR: [42] (Indonesian single hospital) does not support the blood-culture claim.
5. R09-5 to R09-9 MODERATE: further citation mismatches ([22], [24], [17], [20]/[14]) and omission that the MRSA target is already met at EU level per [6].
6. R09-10 MAJOR: Results 3.2-3.3 are number-dense single paragraphs, no question/answer signposting; move sensitivity values to tables.
7. R09-11 MAJOR: Table 3 has 11 columns; undefined best-case and scenario columns.
8. R09-12 MODERATE: two verdict vocabularies and ambiguous "not supported"; resistance used for proportion and incidence.
9. R09-13 MINOR: isolate/patient and R/I wording.
10. R09-14 MODERATE: Figure 1 does not show the 30 to 20 country selection.
11. R09-15 MODERATE: figure formatting (panel labels, 198 mm width, RGBA, pale CI bars, class-specific specs not marked in Figure 3, inconsistent legends).
12. R09-16 MODERATE: table captions/footnotes; identical persistence and exponential smoothing rows in Table 4.
13. R09-17 MODERATE: abstract says "pre-registered" and "after peer review".
14. R09-18 to R09-20 MINOR: figure order, placeholders, STROBE page references, lint.

Number of MAJOR+MODERATE issues: 15 (well above 5).

## Terminology review
- resistance vs non-susceptibility: consistent use of "resistant (R)"; I not counted as R, stated once (2.3). Acceptable.
- isolate vs patient: mixed; see R09-13.
- beta_cum, beta*: consistent notation; but "coefficient", "estimate" and "association" are interchanged, and the negative sign of beta_cum (higher use, lower resistance) is described as "weaker" in the title.
- "not supported": defined in 2.6 as an equivalence-type one-sided test; ambiguous alongside "incoherent/indeterminate" (R09-12).

## Does each Results subsection open with a question and end with an answer?
3.1 and 3.4 yes (descriptive); 3.2 opens with the estimates and closes with the sign-dependence sentence (adequate); 3.3 opens with the required coefficients but ends with a technical caveat, not an answer; 3.5 opens well, ends on a list of best models; 3.6 ends on a null forecasting comparison without an answer to the replication question. Add one-line answers.

## Scores (1-10)
- Novelty: 6
- Rigour: 6
- Statistics: 6
- Reproducibility: 8
- Clarity: 5
- Journal fit: 7

## Recommendation
Major revision (writing, presentation and citation corrections; no new experiments requested by this role).
