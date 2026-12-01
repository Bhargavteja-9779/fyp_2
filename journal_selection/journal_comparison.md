# Journal comparison (D.1–D.4), 2026-12-01

29 candidate journals (all non-MDPI) were sampled. Timelines come from PubMed publisher-deposited
history dates (`scripts/journal_timelines.py`, `scripts/timeline_summary.py`); full numbers in
`timeline_summary.csv`, raw samples in `timeline_samples/`. Sample: up to 120 most recent research
items with abstract (reviews, editorials, letters, comments, case reports excluded), Dec 2025–Nov 2026,
plus up to 120 AMR-topic items.

## Step 1: speed filter (median received→accepted ≤ 90 days)
Passed (all-articles median): Front Microbiol 61, Front Public Health 70, ASHE 74.5, Lancet Infect Dis 83.5,
IJID 85, Int J Med Inform 88.
Failed (> 90 d): J Hosp Infect 97, J Infect 99, JAC-AMR 102, CID 104, OFID 111, CMI 121, eClinicalMedicine 125.5,
J Infect Public Health 126, npj Antimicrob Resist 126, BMC Infect Dis 128.5, JGAR 129.5, Sci Rep 136, IJAA 136,
One Health 139.5, Lancet Reg Health Eur 139.5, JAC 145, ARIC 147, BMC Med 172, PLoS Med 209, Lancet Microbe 239.
Unmeasurable (no history dates deposited): Antimicrob Agents Chemother, Eurosurveillance, ICHE → speed scored lowest; not selectable.

## Step 2: other hard filters on the six fast journals
| Journal | Publisher | JCR 2025 quartile | Scope (pop-level AMR papers, 12 m) | Decision |
|---|---|---|---|---|
| Frontiers in Microbiology | Frontiers Media SA | Q1 (JIF 5.8) — publisher impact page | 225 | KEEP |
| Frontiers in Public Health | Frontiers Media SA | Q1 (JIF 4.1) — publisher impact page | 79 | KEEP |
| Lancet Infectious Diseases | Elsevier (Lancet) | Q1 (aggregators) | 9 | keep, weak scope |
| Int J Infectious Diseases | Elsevier/ISID | Q1 NOT confirmed (aggregators say Q2) | 43 | REJECT (filter 2 unverified) |
| Int J Medical Informatics | Elsevier | unclear | 3 | REJECT (scope) |
| ASHE | Cambridge UP | ESCI/Q3 (aggregator) | 40 | REJECT (filter 2) |

Scope counts: `scope_counts.csv` (`scripts/journal_scope_counts.py`).

## Step 3: weighted scores (D.4; `scores.csv`)
Weights: scope 30%, speed 20%, JIF rank 20%, similarity 15%, reviewer-expectation risk 15%.
Front Microbiol 4.25 > Front Public Health 3.80 > Lancet ID 2.85 (others failed a hard filter).

Reviewer-risk note: Frontiers in Microbiology reviewers are microbiology-oriented and may request
genomic/molecular analyses; Part B2 forbids gene/mutation-level work, so the study must be framed as
population-level surveillance/stewardship epidemiology inside the "Antimicrobials, Resistance and
Chemotherapy" section. Front Public Health (Infectious Diseases: Epidemiology and Prevention) is the fallback.
