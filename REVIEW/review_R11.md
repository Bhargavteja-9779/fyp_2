# Review R11 — Final rejector (Frontiers in Public Health, Infectious Diseases: Epidemiology and Prevention)

## Summary (3 sentences)
The paper links EARS-Net resistant-isolate counts with ESAC-Net total J01 consumption in 20 EU/EEA countries (2005–2019) and fits a two-way fixed-effects binomial distributed-lag model. It finds negative within-country coefficients for MRSA (−1.97) and 3GC-R *E. coli* (−0.99) and an imprecise positive one for carbapenem-resistant *K. pneumoniae*. It then compares these with a post hoc "required coefficient" β* (1.09/0.65/0.36) and concludes that a 20% cut in consumption cannot deliver the MRSA target, and probably not the *E. coli* target.

## Verification performed
- I re-ran the primary fit and β* with the repository code (`run_all.load_data("full")`, `build_panel`, `association.fe_fit`, `robustness.required_beta`; OMP_NUM_THREADS=1). Script: scratchpad `r11.py`. The results reproduce metrics.json exactly: β_cum MRSA −1.971 (SE 0.530), 3GCREC −0.9906, CRKP 3.2702; β* 1.0924 / 0.6526 / 0.3553.
- Most of the abstract and Results numbers are traceable to `results/metrics.json`: assoc.*, a1.required.*, a4.bstar_boot.*, a3.mv_total.*, a3.noyearfe.*, a2.plain.*, a2.longdiff.*, glass.*, test.*, a3.nested_shared.*, and a5.*. I also checked `results/multiverse_specs.csv`. The discrepancies I found are listed below.

## FATAL issue (the one an editor could reject on)

**1. The headline "no" for MRSA (and "probably no" for *E. coli*) rests on the one estimand least suited to the policy question. The estimators closest to the policy estimand cannot exclude β*. And the paper uses as a near-causal "upper bound" an association it disclaims as non-causal and sign-unstable.**

The target is a long-run (11-year), EU-wide, causal effect of a 20% cut. β* is the causal-scale coefficient such a cut would need. The verdict "not supported" is reached by comparing β* with β_cum from a *levels* two-way FE model. That model:
(a) uses year effects, which remove exactly the EU-wide component of consumption change that the target is about (Section 2.4 admits this);
(b) uses lags 0–2 only, a short-run response; the authors' own ref [16] says consumption sets equilibrium levels rather than year-to-year changes;
(c) regresses one trending series on another with residual autocorrelation 0.55 (a4.autocorr.MRSA). This is the classic setting for spurious levels associations. Detrending estimators remove the negative sign, and their confidence intervals include β*:
   - First differences (MRSA, total J01) give +0.28 (−0.71 to 1.28), +0.36 (−0.75 to 1.47), +0.51 (−0.90 to 1.93) and +0.33 (−1.30 to 1.97). All four upper bounds exceed β* = 1.09 (multiverse_specs.csv rows 3, 7, 11, 15).
   - Long differences 2010→2019 are the estimator closest to a decade-long target. For MRSA: −1.41 (−4.25 to **1.43**) OLS and −3.91 (−9.27 to **1.45**) WLS; for 2005→2019 WLS, −3.17 (−7.93 to **1.60**) (a2.longdiff.MRSA.*). All exceed β* 1.09. For 3GC-R *E. coli* (2010 OLS): −0.35 (−1.60 to **0.90**), which exceeds β* 0.65.
   - The 23-country set: MRSA −1.42 (−4.83 to 1.99), not determinable.
   - No year effects: 3GC-R *E. coli* 0.25 (−1.02 to 1.53), not determinable.
   So for MRSA, the "not supported" verdict holds only for estimators that keep the levels trend structure (10/16 total-J01 specs). It fails for every first-difference spec, for the long-difference estimates and in the wider country set. The manuscript reports the long-difference CIs (§3.2) but never states that they fail to exclude β*. §3.3 lists the model without year effects as excluding β*, yet omits the long-difference and first-difference failures.

Logically: §4 and the protocol (§8 DAG) say the association is confounded (IPC, testing intensity) and not causal. If so, its upper confidence bound is not an upper bound on the causal effect. Plausible confounders that bias β_cum *downward* make this concrete. One is hospital activity, which raises both consumption and blood-culture volume and so dilutes the resistant proportion (refs [41,42]). Another is EARS-Net coverage expansion. "β_cum's CI lies below β*" therefore cannot support "the consumption target should not be counted on to deliver the MRSA target" (§4, §5). At the primary upper bound, the model implies that a 20% cut *raises* MRSA incidence by +14%. I recomputed this with `eu_change_for_beta` at hi_t = −0.86, and the pre-registered scenario gives +31% (Table S3). Nobody believes either figure, which shows that the estimate is not on a causal scale and cannot be used as an equivalence bound against a causal requirement. The defensible conclusion from this evidence is "the data are uninformative about whether the consumption target can deliver the resistance targets." That is a much weaker and largely unpublishable claim. The title, abstract and conclusions overstate it.

## Other issues

**MAJOR**

2. **Post hoc analyses dominate; the pre-registered target analysis is demoted.** Pre-registered RQ4 (Analysis E, with inverse problem r*) gives "incoherent" for MRSA (+31.2%, 10.1 to 56.7) and *E. coli* (+16.0%). It appears only in Table S3 and not in the abstract. The pre-registered inverse problem (r*) was dropped ("superseded", §2.10). Every number in the abstract's target sentences (β*, P(reachable), "no specification reached") comes from Amendments A1–A4. Those amendments were written in four successive post-review cycles over about 19 hours (PREREGISTRATION.md lines 186–259), each after results were seen. This is a garden of forking paths. Pre-registered H1 even states the conclusion in advance ("too weak for the −20% target alone", PREREG line 9–12).

3. **"Most favourable specification" figures mix exposures.** The abstract and §3.3/§4 claims that "the most favourable of all specifications implied −10.4% (MRSA) … −8.9% (*E. coli*)" and "even the most favourable one implied about −10%" apply coefficients estimated for *other exposures* to a cut in *total* consumption. MRSA max 0.747 is a **hospital** J01 first-difference spec (multiverse_specs.csv row 43). *E. coli* max 0.579 is **community J01D** with country trends (row 142). CRKP −75.2% uses **community J01** (row 160). A 20% cut in total use is not a 20% cut in hospital or J01D use, so these translations are not interpretable. Note also that the *E. coli* J01D spec (CI 0.09 to 1.07) includes β* 0.65. Likewise, "No specification reached the MRSA or *E. coli* requirement" (abstract) counts 80/64 specifications although β* is defined only for the 16 total-J01 ones (§2.8 admits this).

4. **β* depends on unstated, influential assumptions.** I reproduced the weights:
   - Resistant-isolate weights put **51% (MRSA), 46% (3GCREC) and 75% (CRKP) of β* on Italy**, plus 18% on Portugal for MRSA. These are surveillance isolate counts, which reflect laboratory coverage, not national resistant-BSI incidence. The EU target is defined on EU-27 population incidence, including DE, ES, PL and RO, which are excluded here.
   - The logit non-linearity at Italy's high prevalence (fitted p = 0.34) inflates β* by about 35%: the small-p value is ln(0.85)/mean Δlog x = 0.81, versus 1.09.
   - β* is defined holding the country and year effects at 2019 levels ("all else equal"). The target, however, is an observed 2030-vs-2019 change. ECDC reports that the MRSA target was already reached by 2025 (§1, ref [6]), so "can consumption alone deliver the target" is a counterfactual whose policy relevance for MRSA is unclear. This should be stated in the abstract.
   - β* also assumes that total BSI incidence is invariant to consumption, and that coefficients are spread equally across lags.
   The paper states some but not all of these. Because "at most about a quarter" sensitivity (§3.3) was explored only for weights, timing and lag length, it is not reassuring.

5. **The model used for β* and the scenarios forecasts badly.** On the locked test, the FE model with consumption (M5) has MRSA MAE 4.92 versus 1.78 for exponential smoothing, and 80% PI coverage of 0.65 (test.MRSA.M5). The FE model without consumption (M3) is also the worst consumption-free model (4.39). The paper projects 2030 resistance and β* from a model whose year-effect structure fails out of sample. This should temper the β* conclusions and be discussed.

6. **CRKP estimate is implausible and driven by a few countries.** The coefficient 3.27 (OR 1.37 per 10% more consumption) ranges from −1.72 to 8.79 across leave-one-out fits. It jumps to 8.11 (4.96 to 11.25) when total-care countries are excluded and to 6.32 when countries with data-collection breaks are excluded. Italy holds 75% of the β* weight. The "P = 0.77" in the abstract carries more precision than this instability justifies.

**MODERATE**

7. **"Bootstrap probability that β_cum reached β*" = 0.00 is mis-labelled and over-precise.** It is the share of 499 country-bootstrap replicates, not a probability that the target is reachable. Any such share should be reported as <0.002, not 0.00. It is also conditional on the levels estimator (see issue 1).
8. **Primary inference conflicts with the reconciliation.** Of the six reconciliation steps (Table S2), only the final weighting step (S5 → S6: −1.17 → −1.97, CI −2.71 to 0.37 → −3.08 to −0.86) produces a CI excluding zero. Significance for MRSA therefore hinges on isolate weighting, which gives about 42% of the weight to FR, SE and IT. Unweighted FE gives −0.93 (−1.91 to 0.05).
9. **Protocol decision rule misreported.** §2.5 states the RQ3 rule as "lower MAE than the best consumption-free model". The protocol (PREREG §12) also requires the 95% CI of the paired difference to exclude 0. Other deviations are disclosed but this one is silently restated. The pre-registered 10 ML seeds (reduced to 2) is disclosed, but the justification is weak.
10. **Outcome is a proportion; the target is incidence.** The authors acknowledge this. However, the direction of bias from testing intensity (more cultures → lower resistant proportion → negative bias) is exactly the bias that would produce the negative β_cum. This is not discussed as an explanation of the sign.
11. **Representativeness.** 20 countries hold 46% of the 30 countries' population. DE, ES, PL and RO are excluded, as is the UK (not EU). Conclusions phrased for "the EU 2030 targets" over-reach.

**MINOR**

12. §2.4: "where G is the number of countries (19 for the primary analyses)". G is 20 (metrics `assoc.*.n_countries` = 20); the degrees of freedom are 19.
13. §3.3: "changed these values by at most about a quarter (MRSA 0.83 to 1.09)". For CRKP, lags 0–4 gives 0.473 versus 0.355 (+33%) and equal weights with an immediate cut gives 0.248 (−30%) (a2.bstar_sens.CRKP).
14. §3.5: "persistence for 3GC-R *E. coli* (1.98)". Exponential smoothing ties exactly (M0 = M2 = 1.975), so this should be reported as a tie.
15. Figure 2: the legend overlaps the MRSA row. The figure shows one class-specific estimate for MRSA, while §3.4 reports four (J01C, J01F, J01D, J01M), and the figure does not say which one is plotted. Figure 2 uses bootstrap intervals while the text and abstract use t intervals (MRSA −3.02 to −0.67 versus −3.08 to −0.86). This is captioned but confusing.
16. Figure 3: a single β* line is drawn for specifications on the class-row sample, which have their own β* (a2b.classsample_bstar.MRSA = 1.03).
17. §3.2 reports only the OLS 2010 long difference. The WLS estimates (MRSA −3.91, −9.27 to 1.45; 3GCREC −1.45) are omitted, which is selective.
18. Methods §2.1 says AI assisted "under the authors' supervision", while authors and affiliations are placeholders. Integrity statements (ethics, funding, CRediT) are unfinished. The submission is not desk-ready.
19. "Holm-adjusted p = 0.004" is reported for estimates opposite to the hypothesised direction. This is technically correct under the two-sided H0, but it presents evidence *against* H1 as "significant" alongside the hypothesis. Report it as rejecting β = 0 in the opposite direction.

## Why fewer real issues were not raised
Not applicable: there are 19 issues.

## Scores (1–10)
- Novelty: 5 (the β* framing is new, but it is post hoc and its validity is in doubt)
- Rigour: 3
- Statistics: 4
- Reproducibility: 8 (headline numbers reproduce exactly from code and metrics.json)
- Clarity: 6
- Journal fit: 7

## Recommendation
**Reject** in the current form; the paper could be resubmitted as a substantially reframed manuscript. The central claim does not follow from the evidence once detrended and long-difference estimators are taken into account. It should be reframed as: "within-country associations are sign-unstable and too imprecise to determine whether the consumption target can deliver the resistance targets". The pre-registered results should come first, and the post hoc β* analysis should be presented as exploratory.
