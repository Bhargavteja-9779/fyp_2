# Review R28 (round C3) — final rejector

## Summary
The manuscript links EARS-Net resistant-isolate counts with spliced ESAC-Net total consumption in 20 EU/EEA countries (2005–2019) and fits a protocol-specified binomial two-way fixed-effects distributed-lag model. The pre-registered positive association was not found (MRSA β_cum −1.97, 3GC-R *E. coli* −0.99). A post hoc "required coefficient" β* (1.09, 0.65, 0.36) is then compared with the estimates across weightings and models, and with a 2019–2022 cross-country pandemic comparison. The paper concludes that the data "neither support nor reliably exclude" the claim that the consumption target will deliver the resistance targets, and that consumption does not improve forecasts.

## Verification performed
- Every number in the Abstract and Conclusions was checked against `results/metrics.json` (`assoc.*`, `a7.primary_boot.*`, `a14.*`, `a13.summary.*`, `a13_specs.csv`, `a1.multiverse.*`, Table 3, Table 4). All reported values match.
- I reproduced A14.6 (pandemic comparison) from `run_all.py` lines 1426–1447 with `OMP_NUM_THREADS=1`. This is a reviewer recomputation of 2019–2022 outcomes the authors had already accessed; nothing was written to the repository or the access log. I also refitted the A7.7 wider community-consumption set with and without Spain (scratch scripts only).

## Fatal flaw?
After a real search I found **no fatal flaw**: no data, code or arithmetic error that overturns the paper's stated conclusions. The headline numbers reproduce, the primary bootstrap relabels duplicated clusters correctly (`association.py` lines 50–67), and the hedged conclusion is defensible on two of its three stated grounds: the weighting dependence (A13) and the small identifying variation (A14.1). The most serious problems (issues 1–3) bias the *framing* of the conclusion in one direction. They do not make it false. They need correcting before acceptance.

## Issues

**1 (MAJOR). The pandemic comparison, one of the three pillars of the Abstract and Conclusions, depends on isolate weighting. The paper discounts exactly that weighting elsewhere, and the weighting is not disclosed.**
`run_all.py` line 1442 fits `WLS(dy ~ const + dx, weights = N2019 + N2022)`. Italy carries 24% of the weight. I reproduced the published estimate (MRSA 1.133, 3GC-R *E. coli* 1.040). Unweighted, the slopes are **0.29** (SE 0.77) and **0.46** (SE 0.44). These unweighted values are almost identical to the unweighted first-difference estimates from the 2005–2019 development period (`multiverse_specs.csv`: MRSA fd 0.28 / 0.36). Unweighted, the pandemic pattern therefore does *not* "differ from" the pre-pandemic pattern, contrary to Abstract line 18 and Conclusions line 161. Dropping Portugal alone moves the weighted MRSA slope to 0.64.

The asymmetry matters. Section 3.3 (line 121) and the Discussion (line 145) argue that the "not supported" verdicts are weak because they rely on isolate weighting. Yet the pandemic result that is used to reopen the question rests on the same weighting. Section 2.6, Section 3.3 and the Table 3 footnote do not state that this regression is isolate-weighted.

The paper also reports only the Spearman correlation (−0.05) for the 27-country 2019–2024 descriptive changes (line 129). The Pearson correlation in `a2.desc.MRSA` is −0.26, of opposite sign to the pandemic slope, and it goes unmentioned.

**2 (MAJOR). A stated generalisability caveat comes from a known artefact in the Spanish consumption series.**
Lines 115, 147 and 155 report that in the wider 23-country community-consumption set the MRSA verdict was "not determinable" and that "Spain alone moved it to zero (0.07)". Line 155 concludes that "the results may not hold for the EU as a whole". Spain's community series jumps from 17.5 to 25.6 DDD between 2015 and 2016 (+0.38 on the log scale, `load_esac('J01_community')`). This is the documented switch from reimbursement to sales data (`ESAC_EXTRACTION_REPORT.md` line 384: "Spain reimbursement data until 2015"). The jump is larger than any genuine identifying deviation in the primary panel: the residual SD is 0.062 and no residual exceeds 0.223 (`a14.variation`). Without Spain, the wider 22-country set gives MRSA −3.37 (−5.38 to −1.36), which excludes β*, and 3GC-R *E. coli* −1.07 (−2.25 to 0.10). The manuscript never mentions this break, although the extraction report documents it.

**3 (MAJOR). Robustness scrutiny was applied asymmetrically, and the post hoc reframing makes the conclusion hard to falsify.**
The pre-registered hypothesis failed. The β* framing was adopted after the held-out results were known (Section 2.1). Fourteen amendments followed. Analyses that pointed away from the targets were then challenged repeatedly:
- the country-trend model was promoted after its estimate was known (A11);
- a stricter "all eight fits" rule was added in A13;
- an extrapolation argument was added in A14.1;
- a pandemic comparison was added in A14.6.

Analyses that pointed towards the targets did not get the same scrutiny: the weighting of the pandemic slope (issue 1) and the Spanish artefact (issue 2) went unexamined.

The result is a conclusion ("neither support nor reliably exclude") that almost no data pattern could overturn. The minimum detectable effect of the country-trend model for MRSA (1.12, `a11.trend.MRSA`) already equals β*, and for carbapenem-resistant *K. pneumoniae* it is 5.98 against β* = 0.36. The paper should state plainly what the design *could* have shown. It should also apply each robustness criterion symmetrically, to the pandemic and descriptive analyses as well as to the panel models.

**4 (MODERATE). The pandemic analysis is presented as if it used the EU-wide 16% fall, but the intercept absorbs that fall.**
Abstract line 17 ("When consumption fell by about 16%…"), line 123 and line 145 ("when consumption did fall by about 16%") imply that this analysis answers the identification problem: year effects remove EU-wide variation. The A14.6 amendment itself specifies the slope "net of the EU-wide mean change (intercept)". The slope is identified only from between-country differences in the fall (SD 0.117). The fitted intercept is +0.10 for MRSA, meaning a rise in the logit at zero consumption change. The pandemic comparison is therefore no closer to the policy estimand, the response to a common cut, than the primary model. The text should say so.

**5 (MODERATE). Amendment accounting is incomplete, and A13/A14 precedence is weak.**
Section 2.1 (line 36) says "twelve amendments (A1–A12)" and lists precedence only for A1–A12. Yet A13 and A14 drive the Abstract and Conclusions. According to `git log`:
- A14 was committed at 03:26:09.
- Its roughly 100-line implementation was committed at 03:26:54.
- It ran at 03:27:01.

The amendment text claims it was "committed … before A14 code is written", which is implausible within 45 seconds. A13 (committed at 03:25:11) set its "all eight fits" rule when the unweighted levels and the isolate-weighted trend estimates were already known from A1/A11, as the amendment's own note admits. Section 2.1 should be updated to cover A13–A14 and state this ordering.

**6 (MODERATE). The manuscript is too long and too dense to read.**
The main text runs to about 8,100 words. Fourteen amendments are cross-referenced in the body. Sections 3.2–3.3 report more than 40 interval estimates. Table 3 has 10 columns. A reader cannot recover the main message without the supplement. Most of the robustness detail should move to supplementary tables, keeping one summary display (for example, Figure 3 plus the A13 grid).

**7 (MINOR). For carbapenem-resistant *K. pneumoniae* the "four weightings" are really three.**
The method-of-moments τ² is truncated to 0 (`a13.tau2.CRKP`), so variance-component weights equal isolate weights. The `levels_vc` and `trend_vc` rows in `results/a13_specs.csv` are identical to the `N` rows. This should be stated. Truncation at zero for this highly overdispersed series is itself questionable, because the binomial variance is inflated by country-years with 0–4 resistant isolates.

**8 (MINOR). Some consumption breaks are not in the "documented changes" sensitivity set.**
Lithuania's total consumption falls from 21.0 to 16.2 DDD between 2008 and 2009 (−0.26 on the log scale), which is larger than the 20% cut. Greece rises from 31.1 to 36.9 between 2005 and 2006. Both fall in development years. Neither appears in the excluded set at line 82 (EL, LU, PT, FI, IT), and Lithuania is not covered by the A14.3 splice dummies, which address only 2012 and 2019. The authors should justify this or add the breaks.

**9 (MINOR). The Abstract wording on weighting is imprecise.**
"country-trend models without isolate weighting" (line 17) covers the unweighted fit and the variance-component fit. The variance-component weights still depend on N.

**10 (MINOR). Author-only placeholders remain.**
Authors, affiliations, the repository URL/DOI, CRediT roles, funding, conflict of interest, AI model versions and the ethics exemption are still placeholders (lines 5–9, 86–110 of the rendered file). This is a known human item.

## Why fewer than five MAJOR issues
The headline numbers reproduce. The authors already state the main ecological, identification, power and post hoc limitations. Many earlier concerns (bootstrap primacy, reconciliation, the forecasting rule, access logging) have been addressed. The remaining serious problems are about how the evidence is framed, not invalid numbers.

## Scores (1–10)
Novelty 5; rigour 5; statistics 5; reproducibility 8; clarity 4; journal fit 7.

## Recommendation
**Major revision.** I found no fatal flaw. Acceptance should depend on fixing issues 1–3: disclose and report the unweighted pandemic slope and remove the claim that the pandemic pattern differs; correct or remove the Spain-driven generalisability caveat; and apply the robustness criteria symmetrically.
