# Response to review cycle 1 (R00 editor, R01 clinical, R02 novelty, R03 statistics)

Manuscript version after this response: commit tagged `review-R1` (see STATE/tags.md). All numbers cited below are
in results/metrics.json. New analyses were specified in PREREGISTRATION.md Amendment A1 before they were run and are
labelled post hoc in the manuscript. Status proposals are for the independent verifier; authors do not close issues.

## Summary of the main changes
1. The central question is now answered with a **required coefficient β\*** (the coefficient a 20% consumption cut
   needs to meet each target) compared with the primary estimate and with a **specification multiverse** of 80 (MRSA)
   and 64 (each Gram-negative) specifications (Methods 2.6, 2.8; Table 3; Figure 3). This removes the dependence of the
   conclusion on the sign of β_cum (R01-5, R03-1, R03-2, R00-5).
2. Reconciliation with the opposite-sign panel of Toprak Tuncer et al. (2026) step by step (Methods 2.9; Table S2;
   Results 3.2) (R02-1).
3. Forecast evaluation now isolates consumption with the nested comparison M5/M6 vs M3 on 2020–2024 and on 2022–2024
   (excluding pandemic years) (R03-4, R01-7); prior forecasting work cited (R02-2).
4. Selective reporting corrected: hospital carbapenem use for K. pneumoniae (null) reported; stewardship recommendation
   removed (R01-3, R03-3, R02-5).
5. Pre-registered analyses previously missing were run (total-care exclusion, CRKP pre-2019, full-period refit,
   population weights, GLASS−EU difference) and inference uses t(19) (R03-5, R03-7).
6. Excluded countries named (Methods 2.3; Limitations) (R03-8).

## Point-by-point
| Issue | Response and action | Where | Proposed status |
|---|---|---|---|
| R00-1 | STROBE+RECORD checklist added | supplementary/STROBE_RECORD_checklist.md | fixed |
| R00-2 | Author-only items (names, affiliations, CRediT, funding, COI, repository DOI, ethics confirmation) cannot be completed by the analysis team; listed in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md | checklist | deferred to human authors |
| R00-3 | AI statement now names tool and provider, scope of use, author responsibility and repository record; Methods 2.1 refers to it; exact model/version marked for author confirmation (only the authors can attest it) | AI statement; §2.1 | fixed except model string (human) |
| R00-4 | Independent validation reframed: (a) locked temporal test, (b) non-EU GLASS replication, reported with its difference from the EU estimate; the main conclusion (estimates below β\*) holds in GLASS for 3GC-R E. coli (estimate below β\*) | §2.5, §2.7, §3.6 | fixed |
| R00-5 | Abstract and conclusions rewritten around β\*; scenario figures no longer headlined and explicitly not read as predictions | Abstract; §3.3 | fixed |
| R00-6 | §2.1 states the protocol was committed in the public repository, not on an external registry; post hoc analyses labelled | §2.1, §2.10 | fixed |
| R00-7 | Screen re-run on 72 cited abstracts (0 shared 12-grams); full texts of paywalled works not accessible — stated as limitation of the screen | REVIEW/similarity_report.md | partially fixed (limitation) |
| R00-8 | Title changed to a finding-led statement | Title | fixed |
| R00-9 | Abstract abbreviations reduced to MRSA (defined) and EU/EEA | Abstract | fixed |
| R00-10 | Council Recommendation has no DOI (Official Journal); data sources given with URLs | References | fixed |
| R00-11 | Duplicated percentage removed (sentence deleted); access log described exactly in §2.10 | §2.10 | fixed |
| R01-1 | Proportion vs incidence made explicit in §2.3; assumption discussed in Limitations with direction of bias for β\* | §2.3; §4 | partially fixed (data limitation) |
| R01-2 | MRSA class analyses extended to J01D and J01M (positive, below β\*); J01DD/J01DH not available as community series; stated | §2.8; §3.4 | fixed |
| R01-3 | J01DH for K. pneumoniae (null) reported; stewardship recommendation removed | §3.4; §4 | fixed |
| R01-4 | CRKP instability documented (bootstrap CI, leave-one-out range, clonal spread) | §3.2; §4 | fixed (limitation) |
| R01-5 | See R00-5 and β\* framing; trend result now in Results and abstract conclusion | §3.2–3.3 | fixed |
| R01-6 | Breakpoint transitions discussed; 2011+ sensitivity reported; agents defining resistance listed | §2.3; Table S1 | partially fixed (data limitation) |
| R01-7 | 2022–2024 nested comparison added; "direct test" claim removed | §3.5 | fixed |
| R01-8 | GLASS described as a replication with different surveillance and model, with EU–GLASS difference | §2.7; §3.6 | fixed |
| R01-9 | Fragility reported (trends, multiverse sign shares); abstract states sign depends on specification | Abstract; §3.2 | fixed |
| R01-10 | Policy language softened; "complementary rather than linked" and "use simple extrapolation" removed | §4 | fixed |
| R01-11 | Country sets named and explained; class analyses labelled exploratory with larger country set; longer lags in Table S1 | §2.3; §2.8 | fixed |
| R01-12 | Definitions of 3GC, carbapenem and MRSA testing agents added; intrinsic resistance noted | §2.3 | fixed |
| R02-1 | Reconciliation analysis (Table S2): published spec gives +0.37 (n.s.) on our data; sign turns negative with complete-history sample and binomial model; prior positive panels cited and discussed | §2.9; §3.2; §4 | fixed |
| R02-2 | False claim removed; Jeffrey 2020, Vihta 2024, Cravo Oliveira Hashiguchi 2019 cited; RQ3 presented as confirmation | §1; §4 | fixed |
| R02-3 | Singer 2026, Kachalov 2021, López-Lozano 2019 named in Introduction | §1 | fixed |
| R02-4 | Counter-evidence (Lawes 2015, López-Lozano 2019, Layan 2026) cited; MRSA FQ/J01D tested | §4; §3.4 | fixed |
| R02-5 | Carbapenem finding described as agreeing with Kachalov 2021 and McSorley 2025; sample difference stated | §3.4; §4 | fixed |
| R02-6 | Asymmetry analysis described as weakly identified and exploratory; Rahman 2023 cited for the same design | §2.4 | fixed |
| R02-7 | Emons 2025 summarised as consumption predicting plateau level more than year-to-year changes | §4 | fixed |
| R02-8 | Maugeri 2023 not cited (determinants, not consumption–resistance within-country); Allel 2023 cited; Mülder 2026 already in literature matrix, not needed | §1 | partially fixed (justified) |
| R03-1 | Multiverse incl. first differences, unweighted, trends; conclusion based on β\* which no specification reaches for MRSA/3GC-R E. coli | §2.8; Fig 3 | fixed |
| R03-2 | β\* analysis; scenario verdicts explained as mechanical | §2.6; §3.3 | fixed |
| R03-3 | CRKP class result labelled exploratory, sample stated, J01DH null reported, recommendation removed | §3.4 | fixed |
| R03-4 | Nested comparison M5/M6 vs M3; best-vs-best comparison retained only as labelled; gradient boosting result stated | §2.5; §3.5 | fixed |
| R03-5 | Primary inference now t(19) with Holm; bootstrap as check | §2.4; §3.2 | fixed |
| R03-6 | Unweighted estimator in multiverse brackets the weighting concern; beta-binomial not available in pinned software | §2.8 | partially fixed (justified) |
| R03-7 | Missing pre-registered analyses run; deviations listed accurately in §2.10 | §2.8; §2.10 | fixed |
| R03-8 | Excluded countries named; "EU-level" qualified | §2.3; §4 | fixed |
| R03-9 | Asymmetry described as weakly identified; over-interpretation removed | §2.4; §3.2 | fixed |
| R03-10 | Placebo interval explicitly said not to exclude effects of size β_cum; permutation no longer used as evidence | §3.2 | fixed |
| R03-11 | Prediction intervals: limitation (single rule for all models; horizon extrapolation) | §2.5 | partially fixed (limitation) |
| R03-12 | Required-reduction quantiles no longer reported; superseded by β\* | §2.10 | fixed |
| R03-13 | Linear path retained (pre-registered); direction-of-bias statement now about β\* and logically derived | §4 | fixed |
| R03-14 | GLASS and policy language moderated | §3.6; §4 | fixed |
