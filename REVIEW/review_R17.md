# Review R17 (round C2): Data and generalisation

## Summary
The paper links EARS-Net resistant proportions with hand-assembled ESAC-Net total consumption for 20 EU/EEA countries (2005-2019) and finds negative or unstable within-country associations for MRSA and 3GC-R E. coli, concluding that a 20% consumption cut is not supported as delivering the 2030 targets. It adds a "required coefficient" comparison, a specification multiverse, a locked 2020-2024 forecast test and a GLASS non-EU comparison. The design is transparent, but the data behind the central claim are less stable and less representative than the text suggests.

## New analysis I ran (all in scratchpad, repository untouched)
Using src/amrtargets (build_panel, fe_fit, fe_predict) on the released inputs:
- Balanced 2012-2019, 20 countries, single-vintage exposure (n=160): MRSA -1.55 (-2.89, -0.22); 3GC-R E. coli -0.63 (-1.63, 0.36); CRKP 3.24 (-1.33, 7.82).
- Coverage steps: Italy N doubles in 2018 (MRSA 3591 to 8263), Greece collapses in 2019 (888 to 170). Dropping only Greece-2019 moves CRKP to 3.95 (0.18, 7.72); dropping Italy gives -1.72 (-9.12, 5.68); N capped at 1000 gives 2.38 (-2.05, 6.80).
- Forecast artefact: with year-demeaned exposure, FE+consumption MAE for CRKP falls from 4.38 to 3.92 (M3 4.91), and the MRSA/3GC penalty shrinks by 30-50%. The common 2020-22 consumption shock is otherwise misapplied.
- Identifying variation: residual SD of ln DDD is 0.062; a 20% cut is 3.6 SD; only 2 of 20 countries fell by 20% or more during 2012-2019.
- beta* is robust to weights (my recomputation: MRSA 0.83-0.97, 3GC 0.55-0.59, CRKP 0.25-0.43).

## Issues (details in issues_R17.csv)
1. MAJOR. Italy/Greece coverage steps dominate weights and the CRKP verdict; not mentioned in the data audit.
2. MAJOR. 20-country sample is selected on data availability; excluded countries have higher MRSA (mean 18.5% vs 13.2%); policy statement is over-generalised; the 23-country analysis nullifies MRSA.
3. MODERATE. 3GC-R "negative association" depends on noisy, unbalanced 2005-2011 data; not significant in 2012-2019 balanced fit.
4. MODERATE. EUCAST/CLSI transitions not modelled; 2011 start insufficient.
5. MODERATE. Leakage audit consists of tautological checks and omits real information flows (post-2019 eligibility, test-year N>=30 filter, GLASS eligibility, repeated test access).
6. MODERATE. Forecast test mishandles the pandemic common shock; M3 baseline is itself poor.
7. MODERATE. GLASS "replication" uses pseudo-counts N=100, 4-year panels mostly 2020-2023, heterogeneous enrolment.
8. MODERATE. "No evidence"/"rules out" conflates weak identification, attenuation and low power; no MDE/simulation.
9. MODERATE. CRKP conclusion flips with data-quality restrictions that were not made co-primary.
10. MODERATE. Pandemic surveillance shifts not examined; pooled 2020-2024 MAE.
11. MINOR. Deduplication asserted, not verified.
12. MINOR. "104 country-years, max 6.2%" not traceable; file shows 7.4% (LT 2018).
13. MINOR. Large cross-vintage revisions in older vintages; splice consistency untested.

Only 2 MAJOR and 8 MODERATE issues are raised; no FATAL ones because conclusions are mostly hedged and the MRSA negative sign persists in my re-fits (-1.5 to -2.7), so the paper's main negative finding for MRSA survives data-side stress tests. What does not survive is the strength of the 3GC and CRKP statements and the generalisation.

## Scores (1-10)
Novelty 5; Rigour 5; Statistics 5; Reproducibility 7; Clarity 6; Journal fit 7.

## Recommendation
Major revision.
