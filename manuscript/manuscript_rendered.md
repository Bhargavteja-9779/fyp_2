# Would cutting antibiotic consumption deliver the EU 2030 resistance targets? A country-panel analysis of European surveillance data

Running title: EU antibiotic consumption and resistance targets

Authors: [AUTHOR NAMES]^1^, [AUTHOR NAMES]^2^

^1^ [Affiliation 1]; ^2^ [Affiliation 2]

Correspondence: [Corresponding author name, postal address, e-mail]

Word count (main text): [to be completed at submission]; Figures: 5; Tables: 4; Supplementary tables: 1.

## Abstract

**Background:** In 2023 the Council of the European Union set paired targets for 2030: a 20% fall in total human antibiotic consumption from 2019 and falls of 15%, 10% and 5% in the incidence of bloodstream infections (BSI) with meticillin-resistant *Staphylococcus aureus* (MRSA), third-generation cephalosporin-resistant *Escherichia coli* and carbapenem-resistant *Klebsiella pneumoniae*. Whether the consumption target is expected to deliver the resistance targets has not been tested.
**Methods:** We linked European Antimicrobial Resistance Surveillance Network (EARS-Net) counts of resistant invasive isolates with European Surveillance of Antimicrobial Consumption Network (ESAC-Net) consumption for EU/EEA countries. Pre-registered binomial models with country and year fixed effects estimated the within-country association between log consumption (current and two previous years) and the log-odds of resistance in 2005–2019. We then projected the change in resistant BSI incidence implied by meeting the consumption target, tested forecasts on a locked period (2020–2024), and replicated the association in non-EU countries of the World Health Organization Global Antimicrobial Resistance and Use Surveillance System (GLASS).
**Results:** Across 20 countries, higher total consumption was associated with lower, not higher, resistance for MRSA (cumulative coefficient −1.97; bootstrap 95% CI −3.02 to −0.67) and cephalosporin-resistant *E. coli* (−0.99; −1.69 to −0.35); the estimate for carbapenem-resistant *K. pneumoniae* was imprecise (3.27; −6.55 to 9.90). Meeting the consumption target therefore implied no reduction in MRSA (+31.2%; +10.1 to +56.7) or cephalosporin-resistant *E. coli* incidence (+16.0%; +4.7 to +33.0), and an indeterminate change for carbapenem-resistant *K. pneumoniae*. Models including consumption forecast 2020–2024 resistance less accurately than persistence or exponential smoothing. Class-matched consumption (cephalosporins and carbapenems) was positively associated with carbapenem resistance in *K. pneumoniae* (2.17; 95% CI 0.53 to 3.81).
**Conclusions:** Within-country variation in total antibiotic consumption does not track the EU target resistance indicators, so the consumption target alone gives no empirical basis for expecting the MRSA and *E. coli* targets to be met. Monitoring should pair class-specific consumption with infection prevention indicators. These ecological associations do not establish causal effects.

**Keywords:** antimicrobial resistance; antibiotic consumption; antimicrobial stewardship; surveillance; European Union; bloodstream infection; policy targets; panel data

## 1 Introduction

Bacterial antimicrobial resistance is a leading cause of death worldwide [1,2], and in Europe most of its burden comes from a few pathogen–antibiotic combinations [3,4]. In June 2023 the Council of the European Union adopted five targets for 2030, all measured against 2019 [5]. One concerns consumption: total human use of antibacterials for systemic use (ATC group J01) should fall by 20%. Three concern resistance: the incidence of BSI with MRSA, with third-generation cephalosporin-resistant *E. coli* and with carbapenem-resistant *K. pneumoniae* should fall by 15%, 10% and 5%. The fifth sets a minimum share of WHO Access antibiotics. The targets are monitored separately, indicator by indicator [6,7], and five years before the deadline the consumption target and the carbapenem-resistant *K. pneumoniae* target remain far from being met [6,8].

The pairing of a consumption target with resistance targets implies an expectation that lower consumption will be followed by less resistance. Ecological studies support a positive cross-sectional link: countries that use more antibiotics have more resistance [9–11]. Within countries over time the evidence is weaker and less consistent. Panel analyses report that resistance rises after increases in use but responds little to decreases [12], that resistance frequencies tend towards stable intermediate levels whose height depends on use [13], and that the time lag between use and resistance varies widely [14]. Global analyses estimate elasticities of resistance prevalence to consumption across more than 100 countries [15,16], and European analyses have correlated ESAC-Net consumption classes with EARS-Net phenotypes [17,18]. None of these studies asks the policy question directly: if the consumption target is met, what change in the three resistance indicators does the empirical relationship imply, and is it large enough? Forecasting work on EARS-Net series has not included consumption [19], and projections of consumption to 2030 do not include resistance [8,20].

We addressed this gap with a pre-registered analysis of EU/EEA surveillance data. We estimated within-country associations between consumption and resistance for the three target indicators and five further combinations, allowing for lags and for different responses to rises and falls in use (Section 2.4; Table 2). We translated the estimates into the change in resistant BSI incidence implied by meeting the consumption target and the consumption reduction that each resistance target would require (Section 2.6; Table 3). We tested whether consumption improves forecasts of resistance on a locked later period that contained the large fall in consumption of 2020–2021 (Section 2.5; Table 4), and we replicated the association in an independent set of non-EU countries (Section 2.7; Figure 2).

## 2 Materials and methods

### 2.1 Design and reporting

This was an ecological panel study of routinely collected, aggregated surveillance data, reported following STROBE and its RECORD extension [21,22] (Supplementary checklist). The protocol, including hypotheses, models, splits, metrics and decision rules, was registered in the project repository before consumption data were extracted or any association was estimated; all later changes are listed with dates in the protocol's Deviations section and summarised in Section 2.9. The unit of analysis was the country-year for each pathogen–antimicrobial combination.

### 2.2 Data sources

Resistance data came from EARS-Net through the ECDC Surveillance Atlas (dataset 2025.AMR.YEARLY.SDW9, downloaded on 1 December 2026; licence CC BY 4.0) [23]. For each country, year and combination it reports the number of invasive isolates (blood or cerebrospinal fluid) tested and the number categorised as resistant, counting the first isolate per patient per year. The three target combinations were MRSA, *E. coli* resistant to third-generation cephalosporins (3GC-R) and *K. pneumoniae* resistant to carbapenems. Five secondary combinations were *E. coli* resistant to fluoroquinolones, *K. pneumoniae* resistant to third-generation cephalosporins, *Pseudomonas aeruginosa* and *Acinetobacter* spp. resistant to carbapenems, and *Enterococcus faecium* resistant to vancomycin.

Consumption data came from ESAC-Net as defined daily doses (DDD) per 1 000 inhabitants per day [24]. Because the ESAC-Net interactive database offers no export, values were taken from the machine-readable tables of the ECDC annual reports (text tables of the 2025 and 2021 reports and the downloadable tables of the 2019 report), using the newest report for each country-year. Values that the reports print only as images were transcribed independently and used solely as a check; within rounding, most transcribed values agreed with the machine-readable values, and the remainder matched documented revisions (data/derived/ESAC_EXTRACTION_REPORT.md). The primary exposure was total J01 consumption in the community and hospital sectors combined, the quantity named in the consumption target. Class-level series (2009–2022) supplied the class-matched sensitivity exposures.

External validation used WHO GLASS indicators from the Global Health Observatory: the percentage of *S. aureus* BSI that were MRSA, the percentage of *E. coli* BSI resistant to third-generation cephalosporins, and total antibiotic consumption [25]. We excluded EU/EEA countries and the United Kingdom so that this set was independent of EARS-Net and ESAC-Net. Gross domestic product per capita came from the World Bank via Our World in Data [26].

### 2.3 Inclusion and outcome definitions

Country-years from 2005 to 2024 were eligible. A country-year was included when at least 30 isolates were tested for the combination and consumption was available for the current and two previous consecutive years; a country-combination series was included when it had at least eight development years. Liechtenstein, which does not report to ESAC-Net, was excluded. Values for 2025 were excluded because consumption data were not yet available. Figure 1 shows the flow of country-year records. The outcome was the number resistant (R) out of the number tested; isolates categorised as susceptible, increased exposure were not counted as resistant. Breakpoint standards differed between laboratories and over time; country fixed effects absorb stable differences and year fixed effects absorb changes common to all countries.

### 2.4 Association models (research questions 1 and 2)

For each combination we fitted a binomial generalised linear model with logit link, quasi-likelihood scaling for overdispersion and the number tested as weight:

logit(p~ct~) = α~c~ + γ~t~ + β~0~x~ct~ + β~1~x~c,t−1~ + β~2~x~c,t−2~,

where p~ct~ is the resistant proportion in country c and year t, x is log consumption, α~c~ are country effects and γ~t~ are year effects. The summary measure was the cumulative coefficient β~cum~ = β~0~ + β~1~ + β~2~, the change in the log-odds of resistance for a sustained one-unit change in log consumption; a 10% higher consumption multiplies the odds of resistance by 1.1^β~cum~^. Because country effects are included, β~cum~ is estimated only from changes within countries over time. Inference used standard errors clustered by country and a country-level cluster bootstrap (1 999 replicates) [27]; as pre-registered, the bootstrap interval is the primary interval when the two differ. The three target combinations were tested with Holm's correction [28]; the others are exploratory.

To test whether resistance responds differently to rises and falls in use, we replaced x by the cumulative sums of its positive and negative year-on-year changes, each at lags 0–2, and compared the two cumulative coefficients (β^+^ and β^−^) with a cluster-robust Wald test. Models were fitted with statsmodels [29].

### 2.5 Predictive validation on a locked period (research question 3)

All models were fitted to 2019 and earlier and asked to forecast 2020–2024 for every included country, using observed consumption in the forecast years where a model uses consumption. We compared seven models: persistence of the last observed proportion; a country-specific linear trend on the logit scale; exponential smoothing with trend; the two-way fixed-effects model without consumption; gradient boosting with lagged outcome, lagged consumption, country and year; and the two consumption models of Section 2.4 (symmetric and asymmetric). Year effects beyond 2019 were extrapolated from the last development years. Each model had the same tuning budget (up to 20 configurations), chosen by rolling-origin validation within the development years (training to 2013–2016, validating the next three years). The primary metric was the mean absolute error (MAE) in percentage points; secondary metrics were isolate-weighted MAE, coverage of 80% and 95% prediction intervals (from horizon-specific errors in the inner validation, the same rule for all models) and the binomial log predictive score. The locked period was evaluated once, in a pre-registered release run; this and the external evaluation are the only 2 accesses recorded in the test-access log. The proposed models were compared with the best consumption-free model by the paired difference in absolute error, with a country-level bootstrap interval.

### 2.6 Target scenarios (research question 4)

For each country with 2019 data, scenario S1 lowered consumption linearly from its 2019 level to 80% of that level by 2030; scenario S0 held it at the 2019 level. Using the development-period model, we computed the 2030 resistant proportion under both scenarios with all other terms fixed at 2019 values. Assuming that total BSI incidence (resistant plus susceptible) does not depend on consumption, the relative change in resistant BSI incidence equals the ratio of the two resistant proportions minus one. EU-level changes weighted countries by their 2019 resistant isolate counts (equal weights as sensitivity). The verdict rule was pre-registered: "coherent" if the upper bound of the 95% bootstrap interval lay at or below the target, "incoherent" if the lower bound lay above it, and "indeterminate" otherwise. We also searched for the smallest consumption reduction that would reach each target.

### 2.7 Independent validation in non-EU countries

In GLASS countries outside the EU/EEA and the United Kingdom with at least four years having current and previous-year consumption, we fitted the same fixed-effects model with lags 0–1 to the reported percentages, using a fractional logit model because isolate counts are not published [30], and compared β~cum~ with the EU estimate from the corresponding lag 0–1 model. We also fitted models to 2021 and earlier and forecast 2022–2023.

### 2.8 Sensitivity analyses

Pre-registered sensitivity analyses varied the lag structure (0–1 and 0–4), used consumption on the original rather than log scale, used community-only or hospital-only consumption, added country-specific linear trends, adjusted for log gross domestic product per capita, restricted years to 2011 onwards, raised the isolate threshold to 100, and left out each country in turn. Two placebo tests probed reverse timing and chance: future consumption (one and two years ahead) added to the model, and consumption series randomly reassigned between countries (999 permutations). Class-matched exposures replaced total consumption with the antibiotic class most relevant to each combination: penicillins (J01C) and macrolides (J01F) for MRSA, other β-lactams including cephalosporins and carbapenems (J01D) for 3GC-R *E. coli* and both *K. pneumoniae* combinations, and quinolones (J01M) for fluoroquinolone-resistant *E. coli*. Hospital carbapenem consumption for the three carbapenem-resistant combinations was added after the main results were seen and is labelled exploratory.

### 2.9 Deviations from the protocol

All deviations were dated and recorded before the affected results were viewed, except where stated. Consumption values were restricted to machine-readable sources. Each country's latest run of consecutive consumption years was used so that the asymmetric terms had a single starting point. The pairs cluster bootstrap replaced a wild cluster bootstrap, which is not defined for these models in the software used. Gradient boosting was run with two seeds instead of ten because it was deterministic at this sample size. Prediction intervals used a single rule for all models. The class-matched and income analyses were pre-registered but implemented after the first association results were seen; the hospital carbapenem analysis was not pre-registered.

### 2.10 Ethics, data and code

The study used publicly available, aggregated surveillance data with no individual-level information; no ethics approval was required under the data providers' terms [AUTHORS TO CONFIRM INSTITUTIONAL REQUIREMENTS]. Code, derived consumption tables, split identifiers, configuration files and all result files are available at [REPOSITORY URL / DOI].

## 3 Results

### 3.1 Data

Table 1 summarises the analysed data. The primary combinations included 20 countries each, with 269 development country-years and 366,686 isolates for MRSA, 704,653 for 3GC-R *E. coli* and 166,995 for carbapenem-resistant *K. pneumoniae* (Figure 1). Over the development years the median MRSA proportion fell, 3GC-R *E. coli* rose and carbapenem resistance in *K. pneumoniae* remained low in most countries before rising in a minority; median consumption fell sharply in 2020 and 2021 and then recovered (Figure 5).

### 3.2 Within-country associations between total consumption and resistance

Was a rise in total consumption within a country followed by more resistance? For the three target combinations it was not (Table 2; Figure 2). Higher consumption was associated with lower MRSA resistance (β~cum~ −1.97; bootstrap 95% CI −3.02 to −0.67; Holm-adjusted p = 0.0006), equivalent to an odds ratio of 0.83 for 10% higher consumption, and with lower 3GC-R in *E. coli* (−0.99; −1.69 to −0.35; adjusted p = 0.0112). For carbapenem-resistant *K. pneumoniae* the estimate was positive but imprecise (3.27; −6.55 to 9.90; adjusted p = 0.1062). None of the five secondary combinations showed a clear association (Table 2).

Future consumption did not predict current resistance (placebo coefficient for MRSA −0.52, 95% CI −1.78 to 0.74; for 3GC-R *E. coli* −0.05, −0.37 to 0.27). Reassigning consumption series between countries produced coefficients at least as extreme as the observed one in few permutations (permutation p = 0.019 for MRSA and 0.027 for 3GC-R *E. coli*). Leaving out one country at a time kept β~cum~ between −2.34 and −1.72 for MRSA and between −1.15 and −0.73 for 3GC-R *E. coli*. The negative associations persisted with income adjustment (MRSA −2.03, 95% CI −3.61 to −0.45), but adding country-specific linear trends removed the MRSA association (−0.16, −0.90 to 0.58) and weakened that for 3GC-R *E. coli* (−0.76, −1.53 to 0.01) (Supplementary Table S1). The answer to the first question is therefore no: within countries, total consumption did not move with the target resistance indicators in the expected direction.

### 3.3 Rises versus falls in consumption

Did resistance respond differently to falls in use? The falls coefficient was negative for MRSA (β^−^ −2.43, 95% CI −3.68 to −1.18) and for 3GC-R *E. coli* (−0.95, −1.76 to −0.14), meaning that years after falls in consumption had higher, not lower, resistance. The difference between rises and falls was not statistically significant for any target combination (Holm-adjusted p = 1.000 for MRSA; Table 2), so the data do not separate the two responses.

### 3.4 Predictive value of consumption on the locked period

Did consumption improve forecasts of 2020–2024? It did not (Table 4; Figure 4). For MRSA, the best consumption-free model (exponential smoothing) had an MAE of 1.78 percentage points, against 4.92 and 4.75 for the two consumption models; the best consumption model was 2.97 percentage points worse (95% CI 1.25 to 5.20). For 3GC-R *E. coli*, persistence (MAE 1.98) outperformed the best consumption model by 0.72 percentage points (0.27 to 1.18); for carbapenem-resistant *K. pneumoniae*, persistence (MAE 3.56) outperformed it by 0.86 (0.06 to 2.05). The consumption models' 80% prediction intervals covered 0.65 (MRSA), 0.63 (3GC-R *E. coli*) and 0.94 (carbapenem-resistant *K. pneumoniae*) of observations. The same pattern held for every secondary combination: the consumption models never had a lower error than the best consumption-free model. The locked period included the 2020–2021 fall in consumption, so this is a direct test of whether resistance followed a large fall in use as the model predicted; it did not.

### 3.5 Implications for the EU targets

What change in resistant BSI incidence does meeting the consumption target imply? Under the symmetric model, a 20% fall in consumption by 2030 implied a +31.2% change in MRSA BSI incidence (95% CI +10.1 to +56.7) against a target of −15%, and a +16.0% change for 3GC-R *E. coli* (+4.7 to +33.0) against −10% (Table 3; Figure 3). Both met the pre-registered definition of incoherence, and in 99% and 99% of bootstrap replicates no consumption reduction reached the target. For carbapenem-resistant *K. pneumoniae* the implied change was −39.9% (−84.6 to +171.9) against −5%, an indeterminate verdict. The asymmetric model gave the same verdicts (Table 3). These projections are not predictions that reducing consumption would raise resistance; they show that the observed within-country relationship provides no support for expecting the consumption target to deliver the MRSA and 3GC-R *E. coli* targets.

### 3.6 Class-matched consumption

Did class-matched consumption behave differently? For carbapenem-resistant *K. pneumoniae*, community consumption of other β-lactams (J01D, which includes cephalosporins and carbapenems) was positively associated with resistance across 26 countries (β~cum~ 2.17; 95% CI 0.53 to 3.81). In the exploratory analysis, hospital carbapenem consumption was positively associated with carbapenem resistance in *P. aeruginosa* (0.59; 0.13 to 1.05) and *Acinetobacter* spp. (1.04; 0.21 to 1.87; 7 countries). Class-matched consumption showed no clear association for MRSA (penicillins −0.14, −1.50 to 1.23; macrolides 0.24, −0.43 to 0.91), 3GC-R *E. coli* (0.10, −0.25 to 0.46) or fluoroquinolone-resistant *E. coli* (0.29, −0.08 to 0.68).

### 3.7 Independent validation in non-EU countries

In 17 non-EU GLASS countries, total consumption was positively associated with 3GC-R in *E. coli* (β~cum~ 0.40; bootstrap 95% CI 0.02 to 0.77), unlike the EU estimate with the same lag structure (−0.83; −1.43 to −0.22). For MRSA in 16 countries the association was null (−0.25; −1.36 to 1.22). In the 2022–2023 holdout the consumption model did not forecast better than a linear trend (MAE for MRSA 16.3 versus 13.7 percentage points; for 3GC-R *E. coli* 6.3 versus 6.0). The absence of a positive within-country link in the EU therefore did not hold in this independent set of countries, where cephalosporin resistance in *E. coli* moved with consumption.

## 4 Discussion

The EU's paired 2030 targets imply that less antibiotic use will bring less resistance. In EU/EEA surveillance data from 2005 to 2019, year-to-year changes in total consumption within countries were not followed by the expected changes in the resistance indicators chosen as targets. For MRSA and 3GC-R *E. coli* the association was negative; it was robust to income adjustment, placebo tests and the exclusion of any one country, but sensitive to country-specific trends. Consumption did not improve forecasts of the locked 2020–2024 period, which contained the sharp fall in consumption of 2020–2021. Meeting the consumption target therefore gives no empirical basis for expecting the MRSA and 3GC-R *E. coli* targets to be met, and the carbapenem-resistant *K. pneumoniae* projection was too uncertain to support either conclusion.

These findings sit between two bodies of evidence. Cross-national studies consistently find that higher-consuming countries have more resistance [9–11,31], and our country fixed effects deliberately remove that between-country signal. Within-country studies are more mixed. A European panel found that resistance rose for several years after increases in use but responded little to decreases [12], and an analysis of 887 trajectories found that most resistance series had stabilised or were stabilising by 2019, with consumption predicting the height of the plateau rather than year-to-year fluctuations [13]. Our results extend these findings to the EU target indicators and to a period of falling consumption: when consumption fell, MRSA and 3GC-R *E. coli* did not follow. The global elasticities of Singer and colleagues, estimated across 114 countries and dominated by between-country and long-run variation, are larger than ours [15]; our non-EU replication found a positive association for 3GC-R *E. coli*, so the within-country link may depend on setting, for example on resistance levels or on how much consumption varies.

The negative within-country associations most likely reflect confounding by time-varying national factors rather than a protective effect of antibiotic use. MRSA bloodstream infections declined in Europe while meticillin-susceptible infections did not [32], a pattern usually linked to infection prevention and control rather than to prescribing, and such programmes can coincide with changes in antibiotic use for unrelated reasons. Removal of the MRSA association by country-specific trends fits this interpretation: countries on a long-term downward MRSA path had consumption paths that happened to diverge. For 3GC-R *E. coli*, community-acquired infections, travel and the food chain may matter more than national prescribing [33]. The class-matched results point the same way. Consumption that selects directly for the resistance in question, β-lactams and carbapenems for carbapenem-resistant Gram-negative bacteria, showed positive associations, whereas total consumption, which is dominated by community use of penicillins and macrolides [24], did not.

For policy, the results suggest that the consumption target and the resistance targets should be monitored and pursued as complementary rather than linked objectives. Reducing unnecessary prescribing remains justified by adverse effects, costs and long-run resistance pressure, but its contribution to the 2030 MRSA and 3GC-R *E. coli* targets cannot be assumed. Progress towards those targets is more plausibly driven by infection prevention, which the Council Recommendation also requires. For carbapenem-resistant *K. pneumoniae*, the target furthest from being met [6], class-specific stewardship of broad-spectrum β-lactams and carbapenems in hospitals is the consumption lever with empirical support in our data, and national monitoring would benefit from reporting class-specific hospital consumption alongside the total. Forecasts of the resistance indicators for target tracking should continue to use simple extrapolation: models with consumption did worse.

The study has limitations. First, it is ecological: country-level associations need not reflect effects in patients, and time-varying confounders such as infection-control investment, testing intensity and patient mix are unmeasured; we therefore make no causal claims. Second, EARS-Net does not publish surveillance population coverage, so we modelled resistant proportions and translated them into incidence under the assumption that total BSI incidence is unaffected by consumption; if lower consumption also reduces total BSI incidence, our projections understate its effect. Third, blood-culture practice differs between countries and over time, and higher culturing tends to lower resistant proportions [34]; country effects remove stable differences but not changes. Fourth, consumption is measured in DDD from sales or reimbursement data, and some countries report community data only or changed data sources; restricting to machine-readable report tables reduced transcription error but cannot remove these differences. Fifth, the development period gave at most 15 years per country and 20 countries per primary combination, and the carbapenem estimates were imprecise. Sixth, the class-matched analyses were pre-registered but implemented after the main results were seen, and the hospital carbapenem analysis was exploratory; both need confirmation. Seventh, the 2026 data release contains retrospective corrections to earlier years, which a forecaster in 2019 would not have had.

Future work could use subnational or hospital-level panels, where consumption and resistance are measured on the same population, to test whether class-specific stewardship moves the target indicators; incorporate infection prevention indicators, now collected under the Council Recommendation, as joint exposures; and repeat the target-coherence test as the 2030 data accrue.

## 5 Conclusions

Within EU/EEA countries, total antibiotic consumption did not track the resistant bloodstream-infection indicators targeted for 2030, and adding consumption did not improve forecasts of those indicators. The consumption target alone gives no empirical basis for expecting the MRSA and 3GC-R *E. coli* targets to be met, while class-specific consumption of β-lactams and carbapenems was associated with carbapenem resistance. Monitoring of the targets should combine class-specific consumption with infection prevention indicators.

## Data availability statement

Publicly available datasets were analysed in this study. EARS-Net data: ECDC Surveillance Atlas (https://atlas.ecdc.europa.eu/public/). ESAC-Net data: ECDC annual epidemiological reports (https://www.ecdc.europa.eu/en/antimicrobial-consumption). WHO GLASS data: https://ghoapi.azureedge.net/api/. Derived consumption tables, split identifiers and all result files: [REPOSITORY URL / ZENODO DOI].

## Code availability

All analysis code (Python), configuration and the scripts that generate every table, figure and number in this article are available at [REPOSITORY URL / ZENODO DOI] under the MIT licence.

## Ethics statement

This study analysed publicly available, aggregated surveillance data that contain no information on individuals. [AUTHORS TO CONFIRM WHETHER THEIR INSTITUTION REQUIRES A FORMAL EXEMPTION.]

## Author contributions

[CRediT roles to be completed by the authors.]

## Funding

[To be completed by the authors.]

## Conflict of interest

[To be completed by the authors.]

## Generative AI statement

The authors used [TOOL NAME, VERSION, MODEL, PROVIDER — e.g. Claude Code, Anthropic, model claude-opus-5-5] to assist with literature searching, data extraction, writing and testing analysis code, and drafting the manuscript text. All outputs were checked by the authors, who take full responsibility for the content. Prompts and outputs are available in the project repository.

## Acknowledgments

We thank ECDC, the EARS-Net and ESAC-Net participating laboratories and national focal points, and WHO GLASS for making surveillance data publicly available.

## Figure captions

**Figure 1.** Flow of EARS-Net country-year records into the analysis (all eight pathogen–antimicrobial combinations pooled). Development period 2005–2019; locked test period 2020–2024; external validation in non-EU WHO GLASS countries.

**Figure 2.** Within-country associations between antibiotic consumption and resistance. Points show the cumulative coefficient β~cum~ (lags 0–2; lags 0–1 for GLASS) and horizontal lines its 95% interval: total J01 consumption in EU/EEA countries (circles, cluster bootstrap interval), class-matched consumption in EU/EEA countries (squares, cluster-robust interval) and total consumption in non-EU GLASS countries (diamonds, cluster bootstrap interval). Values below zero indicate lower resistance with higher consumption.

**Figure 3.** Change in resistant bloodstream-infection incidence by 2030 implied by a 20% linear fall in total consumption from 2019, EU level, under symmetric (circles) and asymmetric (squares) lag models, with 95% cluster bootstrap intervals. Vertical black bars mark the 2030 targets.

**Figure 4.** Mean absolute error (percentage points) of forecasts for 2020–2024 from models fitted to 2019 and earlier, by model and target combination. Orange bars are models that use consumption.

**Figure 5.** Total antibiotic consumption (DDD per 1 000 inhabitants per day) and resistant proportions for the three target combinations in included countries: median (line) and interquartile range (band) by year, for years with at least 10 countries. Shaded years are the locked test period.

## References

1. Murray CJL, Ikuta KS, Sharara F, Swetschinski L, Robles Aguilar G, Gray A, et al. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. The Lancet. 2022;399(10325):629-655. doi: 10.1016/S0140-6736(21)02724-0
2. Naghavi M, Vollset SE, Ikuta KS, Swetschinski LR, Gray AP, Wool EE, et al. Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050. The Lancet. 2024;404(10459):1199-1226. doi: 10.1016/S0140-6736(24)01867-1
3. Cassini A, Högberg LD, Plachouras D, Quattrocchi A, Hoxha A, Simonsen GS, et al. Attributable deaths and disability-adjusted life-years caused by infections with antibiotic-resistant bacteria in the EU and the European Economic Area in 2015: a population-level modelling analysis. The Lancet Infectious Diseases. 2019;19(1):56-66. doi: 10.1016/S1473-3099(18)30605-4
4. Mestrovic T, Robles Aguilar G, Swetschinski LR, Ikuta KS, Gray AP, Davis Weaver N, et al. The burden of bacterial antimicrobial resistance in the WHO European region in 2019: a cross-country systematic analysis. The Lancet Public Health. 2022;7(11):e897-e913. doi: 10.1016/S2468-2667(22)00225-0
5. Council of the European Union. Council Recommendation on stepping up EU actions to combat antimicrobial resistance in a One Health approach (2023/C 220/01). Official Journal of the European Union. 2023;C 220:1–20.
6. Giske CG, Högberg LD, Merk H, Leung V, Plachouras D. Antimicrobial consumption and resistance targets remain largely unmet 5 years before 2030, European Union, 2019 to 2025. Eurosurveillance. 2026;31(46). doi: 10.2807/1560-7917.ES.2026.31.46.2600974
7. Högberg LD, Vlahović-Palčevski V, Leung VH, ESAC-Net study group. Mapping nationally adopted targets for antimicrobial consumption and stewardship indicators in the human health domain, 25 European Union/European Economic Area countries, 2025. Eurosurveillance. 2026;31(34). doi: 10.2807/1560-7917.ES.2026.31.34.2500976
8. Bindel LJ, Seifert R. Most European countries will miss EU targets on antibacterial use by 2030: historical analysis of European and OECD countries, comparison of community and hospital sectors and forecast to 2040. Naunyn-Schmiedeberg's Arch Pharmacol. 2025;398(8):10195-10220. doi: 10.1007/s00210-025-03887-5
9. Goossens H, Ferech M, Vander Stichele R, Elseviers M. Outpatient antibiotic use in Europe and association with resistance: a cross-national database study. The Lancet. 2005;365(9459):579-587. doi: 10.1016/S0140-6736(05)17907-0
10. Bell BG, Schellevis F, Stobberingh E, Goossens H, Pringle M. A systematic review and meta-analysis of the effects of antibiotic consumption on antibiotic resistance. BMC Infect Dis. 2014;14(1):13. doi: 10.1186/1471-2334-14-13
11. Olesen SW, Barnett ML, MacFadden DR, Brownstein JS, Hernández-Díaz S, Lipsitch M, et al. The distribution of antibiotic use and its association with antibiotic resistance. eLife. 2018;7:e39435. doi: 10.7554/eLife.39435
12. Rahman S, Kesselheim AS, Hollis A. Persistence of resistance: a panel data analysis of the effect of antibiotic usage on the prevalence of resistance. J Antibiot. 2023;76(5):270-278. doi: 10.1038/s41429-023-00601-6
13. Emons M, Blanquart F, Lehtinen S. The evolution of antibiotic resistance in Europe, 1998–2019. PLoS Pathog. 2025;21(4):e1012945. doi: 10.1371/journal.ppat.1012945
14. Poku E, Cooper K, Cantrell A, Harnan S, Sin MA, Zanuzdana A, et al. Systematic review of time lag between antibiotic use and rise of resistant pathogens among hospitalized adults in Europe. JAC-Antimicrobial Resistance. 2022;5(1):dlad001. doi: 10.1093/jacamr/dlad001
15. Singer BJ, Gleason A, Impalli I, Nagorsen MD, Chae C, Granskog LC, et al. Burden of bacterial antimicrobial resistance associated with modifiable human antibiotic consumption: An observational study. PLoS Med. 2026;23(10):e1005140. doi: 10.1371/journal.pmed.1005140
16. Wang L, Chen H, Zhang Y, Tian Y, Hu X, Wu J, et al. Global antibiotic consumption and regional antimicrobial resistance, 2010–21: an analysis of pharmaceutical sales and antimicrobial resistance surveillance data. The Lancet Global Health. 2025;13(11):e1880-e1891. doi: 10.1016/S2214-109X(25)00308-0
17. McSorley JC. Analysis of ESAC-Net/EARS-Net Data from 29 EEA Countries for Spatiotemporal Associations Between Antimicrobial Use and Resistance—Implications for Antimicrobial Stewardship?. Antibiotics. 2025;14(4):399. doi: 10.3390/antibiotics14040399
18. Toprak Tuncer M, Bayir T, Atessahin A. MRSA Proportion Across European Union Countries: Associations with Antimicrobial Consumption, Livestock Density, and Pesticide Use. Antibiotics. 2026;15(11):1055. doi: 10.3390/antibiotics15111055
19. Sergounioti A, Feretzakis G, Vrahatis A, Kalles D. Exact Forecasting and Event-Based Prediction in Annual EARS-Net Antimicrobial Resistance Series. Studies in Health Technology and Informatics. 2026. doi: 10.3233/SHTI260945
20. Klein EY, Impalli I, Poleon S, Denoel P, Cipriano M, Van Boeckel TP, et al. Global trends in antibiotic consumption during 2016–2023 and future projections through 2030. Proc. Natl. Acad. Sci. U.S.A.. 2024;121(49):e2411919121. doi: 10.1073/pnas.2411919121
21. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. The Lancet. 2007;370(9596):1453-1457. doi: 10.1016/S0140-6736(07)61602-X
22. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) Statement. PLoS Med. 2015;12(10):e1001885. doi: 10.1371/journal.pmed.1001885
23. European Centre for Disease Prevention and Control. Surveillance Atlas of Infectious Diseases: antimicrobial resistance (EARS-Net), dataset 2025.AMR.YEARLY.SDW9. Stockholm: ECDC. Available from: https://atlas.ecdc.europa.eu/public/ (accessed 1 December 2026).
24. European Centre for Disease Prevention and Control. Antimicrobial consumption in the EU/EEA (ESAC-Net) – annual epidemiological reports 2019, 2021 and 2025, with downloadable tables. Stockholm: ECDC. Available from: https://www.ecdc.europa.eu/en/antimicrobial-consumption (accessed 1 December 2026).
25. World Health Organization. Global Health Observatory: indicators AMR_INFECT_MRSA, AMR_INFECT_ECOLI and GLASSAMC_TC (Global Antimicrobial Resistance and Use Surveillance System). Available from: https://ghoapi.azureedge.net/api/ (accessed 1 December 2026).
26. World Bank. GDP per capita, PPP (constant international $), via Our World in Data. Available from: https://ourworldindata.org/grapher/gdp-per-capita-worldbank (accessed 1 December 2026).
27. Cameron AC, Gelbach JB, Miller DL. Bootstrap-Based Improvements for Inference with Clustered Errors. Review of Economics and Statistics. 2008;90(3):414-427. doi: 10.1162/rest.90.3.414
28. Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat. 1979;6(2):65–70.
29. Seabold S, Perktold J. Statsmodels: Econometric and Statistical Modeling with Python. Proceedings of the Python in Science Conference. 2010:92-96. doi: 10.25080/Majora-92bf1922-011
30. Papke LE, Wooldridge JM. Econometric methods for fractional response variables with an application to 401(k) plan participation rates. J. Appl. Econ.. 1996;11(6):619-632. doi: 10.1002/(SICI)1099-1255(199611)11:6<619::AID-JAE418>3.0.CO;2-1
31. Collignon P, Beggs JJ, Walsh TR, Gandra S, Laxminarayan R. Anthropological and socioeconomic factors contributing to global antimicrobial resistance: a univariate and multivariable analysis. The Lancet Planetary Health. 2018;2(9):e398-e405. doi: 10.1016/S2542-5196(18)30186-4
32. Gagliotti C, Högberg LD, Billström H, Eckmanns T, Giske CG, Heuer OE, et al. Staphylococcus aureus bloodstream infections: diverging trends of meticillin-resistant and meticillin-susceptible isolates, EU/EEA, 2005 to 2018. Eurosurveillance. 2021;26(46). doi: 10.2807/1560-7917.ES.2021.26.46.2002094
33. European Centre for Disease Prevention and Control (ECDC), European Food Safety Authority (EFSA), European Medicines Agency (EMA). Antimicrobial consumption and resistance in bacteria from humans and food‐producing animals: Fourth joint inter‐agency report on integrated analysis of antimicrobial agent consumption and occurrence of antimicrobial resistance in bacteria from humans and food‐producing animals in the EU/EEA JIACRA IV – 2019−2021. EFS2. 2024;22(2). doi: 10.2903/j.efsa.2024.8589
34. Sinto R, Lie KC, Setiati S, Suwarto S, Nelwan EJ, Djumaryo DH, et al. Blood culture utilization and epidemiology of antimicrobial-resistant bloodstream infections before and during the COVID-19 pandemic in the Indonesian national referral hospital. Antimicrob Resist Infect Control. 2022;11(1):73. doi: 10.1186/s13756-022-01114-x
