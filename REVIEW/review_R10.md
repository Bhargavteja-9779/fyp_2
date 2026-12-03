# Review R10 - Associate Editor, Frontiers in Public Health (Infectious Diseases: Epidemiology and Prevention)

Files read: manuscript/manuscript_rendered.md, tables 2-4, experiments/PREREGISTRATION.md (sections 1, 8-12, A1-A3), results/metrics.json (GLASS entries), REVIEW/real_reviewer_patterns.md. Figures were not re-viewed in this round.

## Summary (3 sentences)
The paper links EARS-Net resistant-isolate counts to ESAC-Net total consumption in 20 EU/EEA countries (2005-2019) with a two-way fixed-effects binomial model with lags 0-2. It derives the coefficient (beta*) that a 20% consumption cut would need to reach each 2030 resistance target and compares it with the primary estimate, an 80/64/64-specification multiverse, a locked 2020-2024 forecast test and a non-EU GLASS analysis. It concludes that total consumption is too weakly associated with MRSA (and probably 3GC-R E. coli) resistance to deliver those targets alone, while carbapenem-resistant K. pneumoniae is "compatible with a contribution".

## 1. Would it survive review at this journal as it stands?
Not without a major revision. The topic fits the journal and the policy question is useful. Transparency is unusually good: deviations are logged, post hoc work is labelled, and a multiverse is shown. Three problems would stop acceptance.
- The headline claim rests on a post hoc construct (beta*, Amendment A1, written after review cycle 1). The pre-registered hypothesis and verdict rules were not met, and the paper does not say so plainly at the front.
- The sign of the primary association is negative and unstable, yet it is used to argue the relationship is "too weak". The paper does not state that its own identification strategy (year fixed effects) cannot see an EU-wide cut.
- The carbapenem-resistant K. pneumoniae conclusion is much weaker than the abstract suggests.

## 2. The three likely demands from three real reviewers

### Reviewer A: AMR epidemiologist
Demand: explain a significantly negative within-country consumption-resistance association, and show whether it reflects reverse causation, infection control or surveillance artefact. Also justify total J01 as the exposure for MRSA and E. coli.
- Current coverage: partial. The class-specific analysis is present but exploratory and coarse. A lead-term placebo is run, but its interval is too wide to exclude reverse timing (the text admits this). Infection control and blood-culture practice are discussed but untested. EARS-Net coverage and isolate counts are given (Table 1), and breakpoint changes are handled only by a 2011 start.
- Real-reviewer pattern hits: P1, P2, P4, P6 (reverse causation; no class-switching analysis), P16, P22.

### Reviewer B: statistician
Demand: justify inference with G = 19-20 clusters, a model whose sign flips by specification, and a verdict built on a "not supported" equivalence-type test, with the multiverse treated as evidence.
- Current coverage: moderate. t(G-1) intervals, a cluster bootstrap and Holm for 3 tests are present. The multiverse specifications are highly dependent and share countries, so the counts "63 of 80", "52 of 64" and "39% positive" are not independent evidence. They are presented as if they were a vote.
- Beta* is treated as a fixed constant. Its own uncertainty (a 0.83-1.09 range) is shown only as a range, not propagated.
- Real-reviewer pattern hits: P3 (common trends: partly addressed by year FE and first differences), P7, P8, P13, P14, P17.

### Reviewer C: ECDC/policy expert
Demand: the targets are EU-wide incidence targets, while the analysis models within-country proportions with year effects that remove EU-wide changes. Why should this say anything about a coordinated EU-wide 20% cut?
- Current coverage: weak to moderate. The paper admits the problem (Section 2.6, Limitations) and adds a no-year-effects model. That model gives the opposite verdict for 3GC-R E. coli (not determinable), and the abstract does flag this.
- The incidence translation assumes BSI incidence is unaffected by consumption. This is acknowledged as a limitation but is central to beta*.
- The 10 excluded countries include large ones, so "EU" conclusions are really about 20 countries.
- Real-reviewer pattern hits: P19, P20, P5, P21.

## 3. Overclaims, inconsistencies, and post hoc versus pre-registered weight

(a) Pre-registered hypothesis not reported against its own outcome. H1 (PREREGISTRATION.md section 1) predicted a positive association and a shortfall "largest for carbapenem-resistant K. pneumoniae". Section 12 says RQ1 is "supported" only if Holm p < 0.05 and beta > 0. Observed MRSA and 3GC-R E. coli betas are significantly negative, so RQ1 is formally not supported and the "shortfall largest for CRKP" prediction is contradicted. The manuscript's abstract and title instead lead with the post hoc beta* comparison and never state the outcome of H1.

(b) The pre-registered verdicts do not appear in the abstract. The pre-registered scenario verdicts (+31.2% MRSA and +16.0% 3GC-R E. coli, both "incoherent") are relegated to Results. This is defensible, since they follow from the sign. But the post hoc "not supported / 63 of 80" language carries the abstract and title, and most specifications behind it are also post hoc.

(c) The forecast claim for K. pneumoniae favours a post hoc comparison. The abstract says consumption "improved its forecasts slightly". That comes from the post hoc nested M5-vs-M3 comparison (Table 4, rows labelled post hoc). Under the pre-registered RQ3 rule (M5/M6 must beat the best consumption-free model, M0-M3), Table 4 gives M5 MAE 4.52 and M6 4.42 against persistence 3.56 and exponential smoothing 3.83. The log score is -14.2 and -17.9 against -8.2 for persistence. The pre-registered answer is therefore "no added value" for all three pairs, and for CRKP the consumption models are worse than the simple benchmarks. The paired difference interval in the text (-0.40, -2.08 to 0.66) includes zero. Gradient boosting (3.31) wins on MAE, but its isolate-weighted MAE (3.76) is worse than persistence (2.48), and the text does not say this.

(d) Asymmetric reading of uncertainty. For MRSA, wide or sign-unstable evidence is read as "not supported"; the abstract and conclusion state it firmly. For CRKP, a primary CI of -0.97 to 7.51, a bootstrap CI of -6.55 to 9.90 and leave-one-out values from -1.72 to 8.79 are read as "compatible with a contribution". The abstract's "every total-consumption estimate exceeded" the required coefficient is a statement about point estimates only. Table 3 also gives a best-case implied change of -75.2% against a pre-registered scenario of -39.9% (CI -84.6 to +171.9). Both readings are the same under-powered design. The CRKP wording should be "not informative", and the target mismatch (a 5% target that is easy to hit on paper) should not read as support.

(e) "Replication" in non-EU countries is not a replication. In Section 3.6 and the Section 1 description, GLASS is called an "external replication". GLASS 3GC-R E. coli is positive (0.40, 0.05 to 0.75) and MRSA null (-0.25), while the EU estimates are negative. The text says "a difference from the EU lag 0-1 estimate of 1.22 (0.49 to 1.95)". In metrics.json, 1.222 is the GLASS-minus-EU difference, so the wording is misleading: it reads as though 1.22 is the EU estimate. The paper does not discuss that the EU estimate at lag 0-1 (about -0.82 by implication) is far from the lag 0-2 primary (-0.99) only in the sense of sampling, and that the two settings disagree in sign. The Fig. 2 caption says "cluster bootstrap" for GLASS while Section 2.7 describes a fractional logit; clarify.

(f) Title claim versus the paper's own stability finding. The title states the associations are "weaker than the EU 2030 targets require". Yet the primary MRSA association loses significance with country-specific trends (-0.16), the sign changes in 39% of MRSA and 19% of E. coli specifications, and the 23-country MRSA verdict is "not determinable". "Weaker than required" is a statement about an upper bound under one identification strategy. The abstract's final sentence ("do not establish causal effects") is good but sits after conclusions phrased causally ("deliver", "meet"). Add "within-country, year-effect-adjusted" to the title or abstract.

(g) Section 3.3 and the abstract use different denominators. "63 of 80" includes class-specific specifications that beta* (defined for total consumption) was not derived for (Fig. 3 caption admits this). The cleaner statistic is "10 of 16 total-consumption specifications"; the abstract should lead with it. The abstract also says "no specification reached the required value", which is consistent with Table 3 (largest 0.75), but "most favourable specification implied -10.4%" mixes specifications with different beta*.

(h) Date and wording issues. The data download date reads 1 December 2026, which is consistent with the protocol. The 3.3 sentence "the model refitted to 2005-2024 gave a larger coefficient (5.02; 2.14 to 7.90)" uses post-lock data; this is declared in Section 2.10 but belongs under a post hoc label here.

(i) Placeholders remain (author names, repository URL, ethics, funding, conflict, AI model name). These are acceptable as an AI-drafted internal draft, but the journal will return it unread. Code and data availability read as unfilled.

## 4. Is the contribution clear to a busy reader on page one?
Partly. The first-page question (will a 20% cut deliver the resistance targets?) is clear, and the title is long but informative. The abstract is dense: it contains about 20 numbers, three separate counts of specifications, and two unexplained constructs ("required coefficient", "multiverse"). A policy reader will not know that "-1.97" means lower resistance with higher consumption, a counter-intuitive sign that the abstract mentions only in the last Results sentence. The abstract should say in one sentence that estimates were negative, so the finding is not "weak positive" but "no evidence of the expected positive within-country link". It should also name the pre-registered hypothesis result and the main limitation (year effects remove EU-wide changes) before the Conclusions.

## 5. Checklist against REVIEW/real_reviewer_patterns.md
- P1 EARS-Net opportunistic: partly met (counts, thresholds, 2011 start). No stable-reporting restriction beyond the threshold of 100.
- P2 confounding: met only by FE, trends and GDP; infection control untested; it is discussed.
- P3 autocorrelation: no residual ACF/Durbin-Watson/Wooldridge test appears; first differences and trends partly cover it.
- P4 ecological: met (clearly stated).
- P5 causal wording: mostly met; the verbs "deliver" and "meet" in the abstract and conclusions imply an effect.
- P6 reverse causation: partial (lead placebo, underpowered); no class-switching analysis.
- P7 lag justification: met via multiverse.
- P8 multiplicity: Holm for 3; no correction across the multiverse; the number of tests is stated.
- P9 missing data: partly (flow, exclusions); the ESAC extraction report is referenced.
- P10 provenance: met (dataset ID, date, licence).
- P11/P12 assumptions: the incidence translation assumption is listed but not tested; forecasts are benchmarked against naive and ARIMA-like models (met).
- P13 uncertainty: beta* uncertainty is not propagated.
- P14 overfitting/out-of-sample: met (locked period).
- P15 reproducibility: strong in content but URLs are placeholders.
- P16 scope justification: met (the 3 EU targets), but the exclusion of 10 countries needs a sharper discussion.
- P17 exact p-values/N: partly; N country-years per model is not in the abstract.
- P18 limitations: a dedicated paragraph exists but is a single long block. Split it into bullets.
- P19 EU-only claims: the main text confines claims to the 20 countries, but the title says "European countries" and the abstract says "EU" targets.
- P20 policy overreach: moderate; "the consumption target should not be counted on" goes slightly beyond the evidence given the identification limits.
- P21 COVID: the 2020-21 consumption drop is used in the locked test; pre-2020 estimation avoids it (met).
- P22 mechanism: discussed briefly (fitness costs, community versus hospital).
- P23 presentation: Table 3 has 11 columns and is hard to read; consider splitting it.

## 6. Scores (1-10)
- Novelty: 6
- Rigour: 6
- Statistics: 5
- Reproducibility: 8
- Clarity: 5
- Journal fit: 7

## 7. Recommendation
Major revision. The study is honest and well-documented, and I would send it to review. Before that, I would require:
1. State the pre-registered H1/RQ1/RQ3 outcomes explicitly in the abstract and Results, and give them precedence over post hoc constructs. Mark the beta* comparison as post hoc in the abstract.
2. Rewrite the CRKP conclusion as "uninformative".
3. Remove "replication" for GLASS, and fix the 1.22 wording.
4. State plainly that the year-effect design cannot test an EU-wide cut, and that the negative sign is unexplained.
5. Lead the abstract with total-consumption specification counts (10 of 16, 14 of 16).
6. Simplify the abstract and Table 3.
