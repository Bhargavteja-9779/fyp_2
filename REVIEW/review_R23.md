# Review R23 (round C3): novelty, prior art and citation accuracy

## Summary
The manuscript estimates within-country associations between total antibiotic consumption (ESAC-Net) and the resistant proportion of invasive isolates (EARS-Net) in 20 EU/EEA countries, 2005–2019, using binomial models with country and year effects. Post hoc, it derives the coefficient (β\*) that a 20% consumption cut would need to deliver each EU 2030 resistance target (1.09 for MRSA, 0.65 for 3GC-R *E. coli*, 0.36 for CR *K. pneumoniae*) and concludes that the estimated associations fall short of β\* for MRSA, give no support for 3GC-R *E. coli*, and are inconclusive for CR *K. pneumoniae*. It also finds that consumption does not improve 2020–2024 forecasts.

## Scope and method of this review
I ran fresh searches for prior work, last searched 4 Dec 2026:
- PubMed E-utilities (EU 2030 targets × consumption × resistance; EARS-Net AND ESAC-Net 2023–2026; European consumption–resistance panels 2024–2026; UNGA targets);
- OpenAlex (seven query sets, from 2022);
- Europe PMC (including preprints).

I then read the PubMed/OpenAlex abstracts of every substantive literature reference ([6]–[29], [43]–[47]). I read the full texts of Singer et al. [24] (PMC13719055) and Bell et al. [12] (PMC3897982).

**Novelty verdict.** I found no paper that derives a required/benchmark coefficient for the EU 2030 consumption target against the resistance targets. However, four published papers together make the contribution smaller than the manuscript claims:
- Singer et al. [24] estimate consumption elasticities explicitly to inform 2030 (UNGA) target commitments.
- Waterlow et al. [29] compute the infection-incidence reductions required to hit a 2030 resistant-BSI target.
- López-Lozano et al. [23] and Lawes et al. [22] derive use thresholds as "quantitative targets for stewardship".
- Rahman et al. [13] already estimate asymmetry and cross-border spill-overs on a European panel.

Above all, the published elasticities in [24] already imply the paper's headline answer (issue 2).

The paper's literature description contains **one claim that its own cited source contradicts** (issue 1), and several further misdescribed citations (issues 3–6, 8–12). Previous rounds evidently did not check the cited sources against their abstracts or full texts.

## Issues

1. **MAJOR — Discussion para 2 (manuscript_rendered.md line 143): "Associations of the size the targets imply have been reported mainly between countries [9,10,24]" is contradicted by [24] and unsupported by [9,10].**
   - Singer et al. [24] (full text, Results, "Relationship between antibiotic consumption and resistance") report elasticities of resistance prevalence with respect to class consumption of 0.53 (quinolones; the maximum), 0.36 for *S. aureus* with penicillins, and 0.19 for *E. coli*. With low prevalence, logit ≈ log, so these are directly comparable with β\* and are far below 1.09 (MRSA) and 0.65 (3GC-R *E. coli*). Applying them to a 20% cut gives a fall in resistant proportion of 0.8^0.36 → 7.7% (vs the 15% MRSA target) and 0.8^0.19 → 4.2% (vs the 10% *E. coli* target).
   - Olesen et al. [10] compare US states, not countries, and report no coefficient in comparable units.
   - Goossens et al. [9] report rank correlations for outpatient use and mostly pneumococcal or other non-BSI resistance.
   - The paper uses this sentence to argue that the gap between β\* and its estimates is a within- versus between-country issue. The cited between-country evidence is itself below β\*, so that narrative is wrong.

2. **MAJOR — Introduction para 3 (line 28), novelty claim: "none of these studies has asked the question the paired targets pose".**
   - The question is new in form, but its answer is largely derivable from published work that the paper already cites:
     - Singer et al. [24] state in their Background that the elasticities are needed "as countries navigate commitments from the 2024 UN General Assembly resolution to reduce AMR burden by 2030". They then translate a 10% cut into an outcome change, which is the forward version of β\*.
     - Waterlow et al. [29] compute the intervention size needed to meet a 2030 resistant-BSI target.
     - López-Lozano et al. [23] present use thresholds as "quantitative targets for stewardship".
   - The paper describes [24] only as "translated a 10% reduction into avoided deaths" and [23] only as a source on MRSA declines. A reader cannot see how much of the contribution is new.
   - The threshold literature [22,23] also implies non-linear use–resistance relations. The log-linear β\* framework ignores these, and the paper never discusses them.

3. **MODERATE — Ref [15] misdescribed as a within-country panel (line 26: "positive within-country associations ... and 3GC-R *E. coli* [15]"; line 143: "of cephalosporin consumption with 3GC-R *E. coli* [15]").**
   - Toprak Tuncer et al. (*Microorganisms* 2026; PMID 42795599) fit "random-effects generalized least squares (GLS) panel regression models". Random effects pool between- and within-country variation.
   - Antibiotic consumption enters only as an adjustment covariate for the pesticide exposure. These are not within-country estimates, so they are not evidence against the paper's within-country result.

4. **MODERATE — Ref [45] misdescribed (Discussion para 3, line 145: "During the pandemic, MRSA fell in hospitals where antibiotic use did not [44,45]").**
   - Meschiari et al. (PMID 40516754) report the opposite for MRSA. Their abstract states that "a positive relationship between the pandemic intensity and ... MRSA-ID" was seen in 3 of 4 centres, and their conclusion is that the pandemic "was associated with higher usage of broad-spectrum antibiotics and higher incidence of multidrug-resistant bacteria".
   - Only Layan et al. [44] support the sentence.

5. **MODERATE — Ref [13] finding on cross-border spill-over is omitted, and the paper claims the point is untestable (line 141: "an EU-wide cut could act differently, for example through cross-border spread, and these data cannot test that").**
   - Rahman et al. (*J Antibiot* 2023; abstract) found that "usage in neighboring countries increases resistance in a country, independent of usage in that country", using the same kind of European panel.
   - This matters directly for the identification argument. Year effects absorb the shared EU component, so a neighbour-usage effect is removed from β~cum~, and β~cum~ is biased downward as an estimate of the response to an EU-wide cut.
   - The paper describes [13] only as reporting asymmetry and persistence.

6. **MODERATE — JIACRA IV [17] mischaracterised (line 26 and line 143).**
   - JIACRA's consumption–resistance associations are mainly cross-country univariate and multivariate analyses (abstract: "Univariate and multivariate analyses ... at country and European level"). They are not within-country, so "Our estimates differ from ... the integrated EU analysis" (line 143) compares different estimands.
   - The statement "some countries that reduced total consumption saw resistance decline" paraphrases a narrower finding. The source says that a proportion of countries that significantly reduced total AMC registered increasing "complete susceptibility" in indicator *E. coli* from food-producing animals and in *E. coli* from human invasive infections. That is a different outcome from the resistance proportions the paper models.

7. **MODERATE — Incomplete set of comparator panels in the reconciliation and Discussion.**
   - Wang et al. [25] fit a linear mixed model to 26 European countries' EARS-Net data (14 bug–drug pairs) and found resistance "positively associated with ... antibiotic consumption rate". The paper describes it only as "regional analyses have related sales data to resistance". It is in fact one of the "published European panels" that the Discussion says the paper differs from, yet it is left out of that list and of the reconciliation logic.
   - The same applies to McSorley [20], a spatiotemporal EARS-Net/ESAC-Net regression in 29 countries that found overall consumption correlated with key phenotypes. It is cited only for carbapenems.

8. **MINOR — Ref [10] (Olesen 2018) is cited for "Cross-national comparisons show that countries that use more antibiotics have more resistance" (line 26).** It is an analysis across US states.

9. **MINOR — Line 24 support.**
   - Ref [7] (Högberg 2026, a survey of *national* AMC targets in 25 countries) does not support "The targets are monitored indicator by indicator".
   - Ref [8] (Bindel & Seifert 2025, an ARIMA forecast) does not support what ECDC "reported by 2025". Cite [6] alone for the 2025 status, and cite [8] as a projection.

10. **MINOR — Ref [21] is a correction notice.** It is cited as independent evidence alongside [20] ("[19–21]", line 26). Cite the corrected article once, noting the correction.

11. **MINOR — Line 145 attributions.**
    - "[17]" is cited for travel as a contributor to 3GC-R *E. coli*; JIACRA addresses the food chain, not travel.
    - "[22,23]" are cited for MRSA declines linked to "infection prevention and control"; [23] is a threshold analysis and does not study infection prevention and control.
    - Kachalov et al. [19] is a mechanistic transmission model fitted to consumption, whose main conclusion concerns hospital transmission and hospital consumption. Calling it an "earlier European analysis" whose "positive associations" agree with the paper's (line 145), or a "class-specific analysis" (line 26), overstates what it shows.

12. **MINOR — Ref [18] (Emons 2025) is described one-sidedly.** The abstract also reports that consumption predicts the *speed* of approach to equilibrium, and gives "weak evidence that temporal fluctuations in resistance frequency are driven by temporal fluctuations in hospital antibiotic consumption". That point is relevant to the paper's null result for total (mostly community) consumption.

13. **MINOR — Missing recent relevant literature (2024–2026).**
    - Antibiotics 2026;15(12):1205 (doi:10.3390/antibiotics15121205): EU/EEA 2022 cross-sectional analysis of the Access share vs carbapenem resistance, framed against the 65% Access target that the paper sets aside.
    - Bindel & Seifert 2025 (doi:10.1007/s00210-025-04121-y): AWaRe forecasts against the EU Access target.
    - Ajulo & Awosile 2024 (doi:10.1371/journal.pone.0297921): GLASS consumption–resistance analysis, relevant to Section 2.7.
    - Laxminarayan et al., *Lancet* 2026 (doi:10.1016/S0140-6736(26)00979-7): on meeting the 2024 UNGA AMR targets.
    - The systematic review of time lags between use and resistance in Europe (doi:10.1093/jacamr/dlad001): relevant to the lag 0–2 choice.

## Note on the issue count
There are seven MAJOR or MODERATE issues. I found no paper that pre-empts the required-coefficient analysis itself, so I do not rate novelty as fatal.

## Scores (1–10)
- Novelty: 4 (an incremental reframing; the answer was largely implied by [24]).
- Rigour: 6.
- Statistics: 6.
- Reproducibility: 7.
- Clarity: 5.
- Journal fit: 7.

## Recommendation
**Major revision.** The literature framing must be corrected (issues 1–7) before the contribution can be judged. In particular:
- Remove or replace the claim that between-country associations reach β\*.
- Report the β\*-equivalent comparison with Singer et al.'s published elasticities.
- Credit [23,24,29] as precursors of the required-effect framing.
- Fix the misdescribed sources [15], [17] and [45].
