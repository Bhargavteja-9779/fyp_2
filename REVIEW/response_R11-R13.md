# Response to R11 (final rejector), R12 (integrity audit) and R13 (busy reader)

Manuscript v5 (tag `review-R4`). New analysis: Amendment A6 (verdicts by estimator class incl. long differences;
implied change at the largest total-consumption estimate; weighting diagnostics). A6 was written immediately before
running and committed with its results (timing note in the protocol); from A7 onwards amendments are committed first.

| Issue | Action | Where | Proposed status |
|---|---|---|---|
| R11-1 (FATAL) | Conclusion reframed: no specification supports β\* for MRSA/E. coli; exclusion depends on estimator (levels FE exclude; first and long differences mostly include β\*); by-estimator counts in Table 3; Discussion and Conclusions say "no evidence that it will", not "cannot" | Abstract; §2.6; §3.3; §4; §5; Table 3 | fixed |
| R11-2 | Pre-registered scenario verdicts and their demotion disclosed (§2.10); reframing timing disclosed (§2.1); pre-registered H1 result leads | §2.1; §2.10; Table S3 | fixed (disclosed) |
| R11-3 | "Most favourable" now uses total-consumption specifications only (A6.2); counts restricted to the 20 total-consumption specifications | §3.3; Table 3 | fixed |
| R11-4 | Weight dominance (Italy) and population-weighted β\* reported; curvature dependence stated | §2.6; §4 | fixed |
| R11-5 | The model behind β\* forecasts worse than simple extrapolation — stated in §3.5; β\* is a benchmark derived from the target, not from forecast skill | §3.5 | fixed (justified) |
| R11-6 | CRKP instability stated with leave-one-out and pre-2019/total-care results; "compatible but inconclusive" | §3.2; §3.3 | fixed |
| R11-7..19 | "Share of replicates" wording; G = 20/19 df; decision rule with CI; testing-intensity bias direction; 20-country framing; β\* range per pair; ES/persistence tie; legend/caption fixes; weighted long differences in A6 | various | fixed |
| R12-1 (FATAL) | Amendment timing disclosed in protocol and §2.1; future amendments committed separately before running | PREREGISTRATION timing note; §2.1 | fixed (disclosed; cannot be retro-verified) |
| R12-2 (FATAL) | a1/a2 now release-locked in code; log count and retrospective entry described exactly; reruns explained | run_all.py; §2.10 | fixed |
| R12-3 (FATAL) | All previously unreported pre-registered results reported (total-care exclusion for all three, CRKP pre-2019, full-period refits) in §3.2 and Table S3; CRKP total-care exclusion supports β\* and is stated | §3.2; §3.3; Table S3 | fixed |
| R12-4 (FATAL) | Required-reduction bootstrap (499 reps, seed 20261203) disclosed as deviation | §2.10 | fixed |
| R12-5 (FATAL) | AI statement states that peer reviews were AI-simulated, subagents used, record location; model names left for authors to attest | AI statement; §2.1 | fixed except human attestation |
| R12-6 (FATAL) | External time-stamping is a human action (Zenodo/OSF) — added to author checklist; limitation stated in §2.1 | checklist; §2.1 | human_required |
| R12-7 (FATAL) | README/DATASETS state exactly which derived EARS-Net and GLASS data are committed; WHO terms on checklist | README; data/DATASETS.md; checklist | fixed (WHO terms: human) |
| R12-8 (FATAL) | Small-cell rationale added to Ethics statement | Ethics | fixed |
| R12-9 (FATAL) | Deviation list completed (bootstrap; demotion of pre-registered verdicts after test results) | §2.10 | fixed |
| R13-* | Abstract forecasting sentence now "consumption models did not forecast better than simple extrapolation" (gradient boosting result reported in §3.5); "too weak" replaced by "no evidence that…"; Figure 2 caption states interval types | Abstract; §3.5; Fig 2 caption | fixed |
