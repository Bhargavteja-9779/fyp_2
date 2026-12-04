# Datasets (F.3)

Coverage numbers in this file come from `python -c` summaries of the loaders (re-run to update); all analysis
numbers in the manuscript come from `results/`.

## 1. EARS-Net (resistance) — primary outcome
- Source: European Centre for Disease Prevention and Control (ECDC), European Antimicrobial Resistance Surveillance
  Network, via the ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu/public/).
- Version: Atlas dataset Id 2080, mnemonic `2025.AMR.YEARLY.SDW9`, downloaded 2026-12-01 (sha256 in
  data/checksums.sha256). Older vintage `CURRENT.AMR.YEARLY` (Id 354) also exists; not used.
- Licence: CC BY 4.0 (https://www.ecdc.europa.eu/en/copyright); attribution to ECDC required.
- Access: open REST service; `scripts/probe/fetch_ecdc_atlas.py 2080 <out.csv>`.
- Content: per country × year × pathogen–antimicrobial group: number of tested invasive isolates (blood or
  cerebrospinal fluid), numbers S/I/R and % R. One isolate per patient per pathogen per year (EARS-Net protocol:
  first isolate), so patient-level deduplication is done by the network, not by us.
- Size/period: years 2000–2025, 31 country codes (EU/EEA + UK while reporting). Primary pairs: MRSA (2000–2025),
  3GC-R E. coli (2000–2025), carbapenem-R K. pneumoniae (2005–2025); secondary pairs listed in
  PREREGISTRATION.md §5. 2025 excluded (provisional; no consumption data).
- Testing method and breakpoints: local laboratories, CLSI or EUCAST (versions changed over time; most EU
  laboratories adopted EUCAST between about 2010 and 2014). EARS-Net reports the interpreted category.
- Sampling design: passive, laboratory-based surveillance of invasive isolates; population coverage differs by
  country and changed over time (not provided in the Atlas export).
- Known biases: blood-culture sampling intensity differs between countries (higher culturing tends to lower %R);
  coverage changes (e.g. step changes in isolate counts) affect incidence more than proportions; laboratory
  participation not random; small-country instability.
- Prior benchmark use: ECDC annual reports; PLoS Pathog 2025 (887 bug–drug–country series 1998–2019);
  J Antibiot 2023 panel; Antibiotics 2025 (ESAC/EARS 29 EEA countries).

## 2. ESAC-Net (consumption) — exposure
- Source: ECDC European Surveillance of Antimicrobial Consumption Network. The interactive database
  (amc.ecdc.europa.eu) is a Power BI embed without an export endpoint; values were therefore taken from the
  machine-readable tables of the ECDC annual epidemiological reports (2025 report for 2019–2025, 2021 report for
  2012–2018, the 2019 report's downloadable tables for earlier years). Values printed only as images were transcribed
  independently and used only as a cross-check, never in the analysis.
- Derived files (versioned in Git, CC BY 4.0, ECDC attribution): data/derived/esac_consumption_long.csv (every
  vintage, with report/table/page provenance), esac_consumption_panel.csv and esac_exposure_machine.csv (analysed
  exposure).
- Unit: DDD (ATC/DDD index version used by ECDC in each report) per 1 000 inhabitants per day; sectors:
  community, hospital, total. Some countries report total care only or reimbursement data (flagged).
- Coverage/extraction checks: data/derived/ESAC_EXTRACTION_REPORT.md; vintage agreement and reliability ratio
  (Amendments A5.4, A14.4); information flows from the held-out period: data/INFORMATION_FLOWS.md.
- Known biases: sales vs reimbursement data; DDD revisions by WHO over time; hospital data missing for some
  countries/years; vintages revised retrospectively.

## 3. WHO GLASS via Global Health Observatory — independent external validation
- Indicators: AMR_INFECT_MRSA (% MRSA among S. aureus BSI), AMR_INFECT_ECOLI (% 3GC-R among E. coli BSI;
  SDG 3.d.2), GLASSAMC_TC (total antibiotic consumption, DDD/1000/day). Years 2016–2024.
- Access: GHO OData API https://ghoapi.azureedge.net/api/<code> (open). Terms: WHO copyright/licensing
  (https://www.who.int/about/policies/publishing/copyright). Raw GHO files are not redistributed, but the subset of
  rows used in the release run is archived in data/derived/glass_panel_used.csv (WHO attribution) because WHO revises
  GHO data; the authors must confirm that WHO terms permit this.
- Use: non-EU/EEA/UK countries only (independent of EARS-Net/ESAC-Net). After pre-registered restrictions:
  16 countries (MRSA) and 17 (3GC-R E. coli) with ≥ 4 usable years (2017–2023).
- Known biases: percentages without denominators; heterogeneous laboratory capacity; consumption from
  import/sales data of varying completeness.

## Data not used (and why)
- ResistanceMap (One Health Trust): terms restrict use to informational/educational purposes; no open licence.
- IQVIA MIDAS: proprietary.
- ESVAC (animal sales): not needed for the pre-registered question (One Health extension not planned).
- CDC NHSN: single country.
