# Review R02 — Novelty and prior art (Frontiers in Public Health, Original Research)

Reviewer role: R2, novelty and prior-art check. Manuscript read: `manuscript/manuscript_rendered.md` (211 lines). I also checked `tables/table2_associations.md`, `tables/tableS1_sensitivity.md` and `manuscript/references/verification.csv`.

## Summary of the paper (3 sentences)
The authors link EARS-Net resistant-isolate counts to ESAC-Net total J01 consumption in about 20 EU/EEA countries (2005–2019). They fit pre-registered two-way fixed-effects binomial models with lags 0–2 and report negative within-country associations for MRSA (β_cum −1.97) and 3GC-R *E. coli* (−0.99), with an imprecise estimate for carbapenem-resistant *K. pneumoniae*. From these estimates they conclude that meeting the EU 2030 consumption target implies no reduction in the MRSA and 3GC-R *E. coli* indicators, that consumption does not improve forecasts for 2020–2024, and that class-matched β-lactam use is positively associated with carbapenem resistance.

## Literature search performed
I ran 25 queries in total. Scripts and raw outputs are in the session scratchpad.
- **PubMed E-utilities (17 queries):**
  - EU 2030 targets with consumption and resistance;
  - ESAC-Net/EARS-Net panel and fixed-effects studies;
  - EARS-Net forecasting;
  - out-of-sample validation of use–resistance models;
  - MRSA consumption trends and panels in Europe;
  - carbapenem use and *K. pneumoniae* across countries;
  - 3GC and *E. coli* consumption;
  - panel, fixed-effects and within-country designs;
  - threshold and nonlinear time-series models;
  - reversibility after use reduction;
  - GLASS ecological panels;
  - COVID-19 consumption fall and resistance;
  - MRSA with infection prevention and control (IPC) time series;
  - Kenyon et al.;
  - dynamic panel, Granger and difference-in-differences designs;
  - lagged country-level models;
  - ML and ARIMA forecasting;
  - hospital carbapenem use with *Acinetobacter*/*Pseudomonas*;
  - feasibility of the EU targets;
  - recent European ecological studies (2023–2026).
- **OpenAlex (7 queries).**
- **Crossref (5 queries).**
- **Europe PMC (3 queries).**

Abstracts of every candidate below were retrieved through OpenAlex or PubMed and read.

**Bottom line on novelty.** I found no paper that tests whether the 2023 Council Recommendation's consumption target is quantitatively coherent with its three resistance targets. Giske 2026, Högberg 2026, Bindel & Seifert 2025 and Waterlow 2025 monitor or project indicators separately or address the UN targets. The **policy-translation framing (RQ4) is therefore new**, and that is the paper's main contribution. Several other novelty statements in the Introduction are inaccurate, however. The Discussion also leaves out or mis-describes prior within-country panels on the same networks that report the **opposite sign**. RQ3 (consumption does not beat naive forecasts) has largely been shown before.

## Claim-by-claim check

| # | Claim (location) | Verdict | Prior art found |
|---|---|---|---|
| C1 | "Whether the consumption target is expected to deliver the resistance targets has not been tested." (Abstract l.15; Intro l.26) | **Supported, but needs softening** | No direct test found. Closest: Singer 2026 (ref 15) translates a 10% use reduction into AMR deaths (global); Kachalov 2021 (10.1371/journal.pcbi.1008446) runs counterfactual consumption reductions for CRKP and ESBL-*K. pneumoniae* in 11 European countries from ESAC-Net/EARS-Net; López-Lozano 2019 (10.1038/s41564-019-0410-0) derives "quantitative targets" for use from resistance thresholds. These are conceptual predecessors and should be named. |
| C2 | "Within countries over time the evidence is weaker and less consistent." (Intro l.26) | **Misleading** | Within-country (two-way FE / distributed-lag) panels on the same European networks mostly report **positive** associations: Rahman 2023 J Antibiot (ref 12); Rahman 2023 *Front Public Health* (10.3389/fpubh.2023.1170426, not cited, same journal); Zhang 2019 Front Pharmacol (10.3389/fphar.2019.01145, not cited); Toprak Tuncer 2026 *Antibiotics* (ref 18). |
| C3 | "European analyses have correlated ESAC-Net consumption classes with EARS-Net phenotypes [17,18]" (Intro l.26) | **Mis-description of ref 18** | Toprak Tuncer 2026 (10.3390/antibiotics15111055) is a **two-way fixed-effects** panel of 27 EU countries, 2013–2023 (297 country-years), with Driscoll–Kraay SEs. Human consumption is **positively** associated with MRSA proportion (β = 0.523, p < 0.001) and the result is robust across specifications. This is the same estimand as RQ1 for MRSA, on largely the same data, with the opposite sign. It is never discussed. |
| C4 | "Forecasting work on EARS-Net series has not included consumption [19]" (Intro l.26) | **Incorrect** | Jeffrey 2020 Wellcome Open Res (10.12688/wellcomeopenres.16153.1): European country-level annual resistance 2012–2016, forecasting models compared, covariates including consumption; "a naïve forecasting model was consistently the most accurate". Cravo Oliveira Hashiguchi 2019 Eurosurveillance (10.2807/1560-7917.ES.2019.24.20.1800445): resistance proportions for eight priority combinations in EU/EEA/OECD countries to 2030, with linear-regression and random-forest members "informed by projections of antibiotic consumption". Vihta 2024 Commun Med (10.1038/s43856-024-00606-8): held-out-year ML forecasts of BSI resistance using antimicrobial usage; "previous value taken forwards" is almost as good as XGBoost. |
| C5 | "projections of consumption to 2030 do not include resistance [8,20]" (Intro l.26) | **True of refs 8 and 20 only** | Cravo Oliveira Hashiguchi 2019 projects resistance to 2030 conditional on projected consumption (see also OECD 2019, 10.1787/33cbfc1c-en). |
| C6 | Asymmetric rises vs falls (RQ2) as a contribution (Intro l.28) | **Not new** | Rahman 2023 J Antibiot already estimated increase/decrease asymmetry on 26 countries × 26 combinations. A numerical comparison is required. |
| C7 | Locked-period test as "a direct test of whether resistance followed a large fall in use" (Results 3.4, l.100) | **Partly new** | No prior paper used 2020–2024 EARS-Net as a held-out shock with consumption. However, Layan 2026 Lancet Digit Health (10.1016/j.landig.2025.100972) shows MRSA and ESBL-*E. coli* incidence fell in French hospitals in 2020–22 while some antibiotics rose. Meschiari 2025 CMI (10.1016/j.cmi.2025.06.009) shows the same decoupling across 9 European hospitals. Both are needed to interpret the shock. |
| C8 | MRSA decline driven by IPC rather than prescribing (Discussion l.120) | **Under-referenced and one-sided** | Lawes 2015 Lancet Infect Dis (10.1016/S1473-3099(15)00315-1) and López-Lozano 2019 (Northern Ireland MRSA) attribute part of national/regional MRSA declines to **class-specific** use reductions (fluoroquinolones, cephalosporins, co-amoxiclav, macrolides), with thresholds. Giske 2026 (ref 6) reports the MRSA target already achieved while the consumption target is not. That is consistent with the authors' finding and should be said. |
| C9 | Class-matched carbapenem association (Results 3.6; Discussion l.120, l.122) | **Confirmatory, not new** | Kachalov 2021 (ESAC-Net/EARS-Net, 11 countries) concluded that hospital consumption and nosocomial transmission dominate CRKP. McSorley 2025 (ref 17) reports carbapenem use correlating with key phenotypes. |
| C10 | Non-EU GLASS replication (Section 3.7) | **Modestly new** | Allel 2023 Lancet Planet Health (10.1016/S2542-5196(23)00026-8) and Singer 2026 used global country panels. A within-country GLASS replication is a reasonable addition. |

## Issues

**R02-1 (MAJOR). Prior within-country panels with the opposite sign are omitted or mis-described.**
The headline negative within-country association for MRSA and 3GC-R *E. coli* conflicts with four earlier panels on largely the same data:
- Toprak Tuncer 2026 (ref 18), two-way FE: MRSA β = +0.523, p < 0.001.
- Rahman 2023 J Antibiot (ref 12): resistance rises for ≥4 years after usage increases.
- Rahman 2023 Front Public Health (not cited): FE and lagged-dependent-variable bounds, positive effects.
- Zhang 2019 Front Pharmacol (not cited): static and dynamic panels, +10% human use gives roughly +8–10% FQ-R in *P. aeruginosa*.

The Introduction calls the within-country evidence "weaker and less consistent". The Discussion (l.118) cites ref 12 as finding that resistance "responded little to decreases" but leaves out its positive response to increases. Ref 18 is described only as a correlation study. A reader cannot tell that this paper reverses earlier FE results. That makes the main empirical claim surprising, and a surprising claim needs an explicit reconciliation.
Fix: reproduce the Toprak Tuncer specification on the authors' data (2013–2023, linear MRSA% on DID, country and year FE, Driscoll–Kraay SEs). Then change one element at a time (period 2005–2019, log exposure, binomial isolate weighting, lags 0–2, ≥30-isolate/≥8-year inclusion) and report where the sign changes. Add a paragraph and a supplementary table that compare Rahman's β⁺/β⁻ and Toprak's β with this paper's estimates on a common scale.

**R02-2 (MAJOR). The claim that EARS-Net forecasting has not included consumption is false, and RQ3 largely replicates Jeffrey 2020.**
- Jeffrey 2020 already compared forecasting models on European country-level resistance with consumption covariates and found naive forecasts most accurate. That is essentially RQ3's result.
- Cravo Oliveira Hashiguchi 2019 projected the same priority combinations to 2030 from projected consumption.
- Vihta 2024 found that previous-value forecasting nearly matches ML models that use usage data.

Fix: delete "Forecasting work on EARS-Net series has not included consumption" and the projection claim (l.26). Cite these three papers and compare the MAE of persistence and ETS with Jeffrey 2020 and Vihta 2024. Reframe RQ3's novelty narrowly: a pre-registered, locked test spanning the 2020–21 consumption shock.

**R02-3 (MODERATE). The policy-translation novelty (C1) should name its predecessors and compare numerically.**
Singer 2026 translates a 10% lower use into AMR deaths and finds modest effects. That is qualitatively close to the authors' conclusion, yet it is cited only for elasticities. Kachalov 2021 ran counterfactual consumption reductions for *K. pneumoniae* on ESAC-Net/EARS-Net inputs. López-Lozano 2019 (already verified in `manuscript/references/verification.csv` but not cited) proposes use thresholds as stewardship targets.
Fix: cite all three. Report the change in MRSA and 3GC-R *E. coli* implied by Singer's EU elasticities for a 20% use reduction next to Table 3. State that the paper's novelty is the test against the specific Council targets.

**R02-4 (MODERATE). The MRSA confounding interpretation cites only one side.**
Lawes 2015 and López-Lozano 2019 found that MRSA declines in Scotland and Northern Ireland were associated with class-specific reductions (fluoroquinolones, cephalosporins, co-amoxiclav, macrolides) alongside IPC. Layan 2026 and Meschiari 2025 document MRSA and ESBL decreases during COVID despite stable or rising hospital antibiotic use. Giske 2026 shows the MRSA target already met.
Fix: add these to the Discussion (l.120). They support the confounding/IPC interpretation for 2020–2024 but contradict it for the class-specific link. Note that the class-matched MRSA estimates (J01C −0.14, J01F 0.24; Table S1) do not test fluoroquinolones or cephalosporins, the classes those studies implicated.

**R02-5 (MODERATE). The class-specific carbapenem finding is confirmatory, and its contrast with total consumption is confounded by sample.**
Kachalov 2021 and McSorley 2025 already link hospital β-lactam and carbapenem use to CRKP in Europe. The exposure in Results 3.6 is *community* J01D. Carbapenems are essentially hospital-only, so this is mostly cephalosporin use. It is estimated on 26 countries, 233 country-years and 2009–2022 data. The total-J01 estimate uses 20 countries and 2005–2019 (Table 2 vs Table S1). The Discussion's contrast ("β-lactams and carbapenems … showed positive associations, whereas total consumption … did not", l.120) mixes samples.
Fix: cite the prior work. Re-estimate total J01 on the identical 26-country, 2009–2022 sample. Describe the exposure accurately (community cephalosporins and other β-lactams).

**R02-6 (MINOR). The asymmetry analysis (RQ2) was done before.**
Rahman 2023 J Antibiot estimated asymmetric responses on the same networks.
Fix: state that RQ2 replicates Rahman's design and compare the two sets of estimates numerically.

**R02-7 (MINOR). Emons 2025 (ref 13) is summarised incompletely.**
The source also reports that consumption predicts the *speed* of approach to the plateau, and gives "weak evidence that temporal fluctuations … are driven by … hospital antibiotic consumption". Both points bear on the class- and sector-specific argument.
Fix: correct the summary at l.118.

**R02-8 (MINOR). Relevant European ecological work that supports the paper's interpretation is missing.**
- Maugeri 2023 Global Health (10.1186/s12992-023-00913-0): in 30 European countries, AMR was "not necessarily" lower with lower consumption, and only 31.5% of governance's effect on AMR ran through consumption. This supports the confounding narrative.
- Allel 2023 Lancet Planet Health: global panel with GLASS data, relevant to Section 2.7.
- Mülder 2026 Int J Antimicrob Agents (10.1016/j.ijantimicag.2026.107903): European cross-country consumption–AMR mortality slope used for policy translation. It should be contrasted with the within-country result.

Fix: cite these and add one sentence each.

## Scores (1–10)
- Novelty: 5 (the target-coherence framing is new; the components are largely not)
- Rigour: 6
- Statistics: 6
- Reproducibility: 7
- Clarity: 7
- Journal fit: 8

## Recommendation
**Major revision.** The paper is not made redundant: no prior study tests the Council's paired targets. However, the Introduction's gap statements are partly false (C3, C4, C5), and the central negative within-country result contradicts uncited or mis-described FE panels on the same networks. The paper cannot be accepted until R02-1 and R02-2 are resolved, including the specification-reconciliation analysis.

I raise 5 MAJOR+MODERATE issues. Statistical design questions beyond novelty are left to the R3 reviewer.
