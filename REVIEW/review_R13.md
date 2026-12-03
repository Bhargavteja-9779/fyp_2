# Review R13 (quick public-health reader)

Scope note: I read the title and abstract, the last paragraph of Section 1 ("We addressed this"), the figure captions and figures 1 to 5 as instructed. My first read of the manuscript returned about 120 lines, which ran past the Introduction into Sections 2 and 3.1 to 3.5. I have not relied on that extra text for scores, except where a row in the CSV says so.

## (1) What the paper claims and its main contribution

The paper asks whether a 20% cut in total antibiotic consumption could deliver the EU 2030 resistance targets. Within-country associations (2005 to 2019, 20 countries) are negative for MRSA and E. coli 3GC-R, so the pre-registered positive hypothesis is not supported, and consumption does not improve forecasts. The main contribution is a target-derived benchmark coefficient (β*) that each target would require, compared with a specification multiverse.

## (2) Three numbers I would remember

1. MRSA within-country coefficient: β_cum = -1.97 (95% CI -3.08 to -0.86).
2. Required coefficient for MRSA: β* = 1.09.
3. Required coefficient for E. coli 3GC-R: β* = 0.65.

## (3) Confusing or misleading points

- The abstract's conclusion says associations are "too weak", but the MRSA estimate is negative. A negative sign means cuts would raise resistance, which is a different message from "weak positive".
- Figure 4 (panel C) shows gradient boosting, which uses consumption, with MAE 3.31, below the best consumption-free model (3.56). The abstract says "Consumption did not improve forecasts". The protocol's decision rule compares only M5/M6 with M0 to M3, and the figure does not explain this.
- Figure 2's legend says "bootstrap 95% CI" for total EU estimates, but the abstract's primary intervals (for example MRSA -3.08 to -0.86) look like cluster-robust t intervals. The figure mixes methods without saying so.
- The abstract calls the hypothesis "pre-registered", while the Methods say the protocol was not registered on an external platform.
- Terms used without definition in the abstract: β*, "required value", BSI, multiverse, specification curve, J01, DDD, MAE.
- Figure 1 gives "30 countries excl. Liechtenstein" and the 10 exclusions, which is hard to reconcile with the stated denominator.
- Figure 5 panel labels A and D overlap the subplot titles, and the legend in Figure 2 sits over the MRSA data.

## (4) Scores and recommendation

- Novelty: 6/10
- Rigour: 6/10
- Statistics: 5/10
- Reproducibility: 7/10 (code and data availability are described)
- Clarity: 5/10
- Journal fit: 6/10

Recommendation: major revision. The required-coefficient idea is interesting, but the abstract's sign and forecast messages need rewriting before the paper can be judged on its substance.
