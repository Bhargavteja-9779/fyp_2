# Data feasibility probe (run 2026-12-01 UTC)

All files under `data/raw/<source>/` (gitignored). Scripts: `scripts/probe/`. Manifest: `data/raw_manifest.csv`. Nothing committed.
Downloaded content treated as data only. Hosts outside the allow-list are reported as blocked (proxy 403).

## 1. ECDC Surveillance Atlas, EARS-Net AMR: WORKS (best source)
- Base: `https://atlas.ecdc.europa.eu/public/AtlasService/rest/` (endpoints read from `Js/app/ecdc.js`; no auth).
- Call chain (script `scripts/probe/fetch_ecdc_atlas.py DATASET_ID OUT.csv`):
  1. `GET GetDatasets` -> 1301 dataset vintages. AMR ones: `CURRENT.AMR.YEARLY` (Id 354), `2025.AMR.YEARLY.SDW9` (Id 2080), plus older vintages 2014..2024 (e.g. 2004 = `2024.AMR.YEARLY.SDW_007`). Foodborne AMR: `CURRENT.FWD.AMR.YEARLY` (1296), not downloaded.
  2. `GET GetHealthTopicsForDataset?datasetId=354` -> AMR (HealthTopic Id 4).
  3. `GET GetPopulationsForHealthTopicAndDataset?datasetId=354&healthtopicId=4` -> 38 "population" strings of form `Pathogen|Antimicrobial group`.
  4. `GET GetIndicatorMeasuresForHealthTopicDatasetAndPopulation?datasetId=354&healthtopicId=4&measurePopulation=<pop>` -> measure Ids (R%, total tested, R count, I count, S count, plus data-quality completeness measures).
  5. `POST post/GetMeasureResultsForTimePeriodAndGeoLevel` JSON `{"measureIds":"id1,id2,..","timeCodes":null,"startTimeCode":"1990","endTimeCodeExcl":"2030","geoLevel":2}` -> country x year rows (fields GeoCountry, TimeCode, YValue, N, ...).
  (Also exists: `GetMeasuresResultsExportFile?...` CSV export; not needed.)
- Files: `ears_net_current_amr_yearly.csv` (dataset 354: years 2000-2023) and `ears_net_2025_amr_yearly_sdw9.csv` (dataset 2080: years 2000-2025 present). Long format: health_topic, population, measure_code, measure_label, unit, country, year, value, n_denominator, n_missing.
- Coverage: 31 country codes (EU/EEA 30 + UK, ECDC codes e.g. EL=Greece, UK), pathogens: E. coli, K. pneumoniae, P. aeruginosa, Acinetobacter spp., S. aureus (MRSA), S. pneumoniae (penicillin, macrolides), E. faecalis, E. faecium; drug groups: aminoglycosides, carbapenems, 3rd-gen cephalosporins, fluoroquinolones, aminopenicillins, vancomycin, HL-gentamicin, ceftazidime, pip-tazo, combined resistance, plus data-quality completeness. 89,775 / 94,867 rows (incl. empty cells where N=0; ~97-99% rows non-empty value).
- Both R% (`*.R.PROPORTION`) and tested-isolate counts (`*.COUNT`, `n_denominator`) are present; also R/I/S counts. Sepsis/bloodstream (invasive isolates: blood+CSF) only.
- Licence: ECDC copyright page https://www.ecdc.europa.eu/en/copyright : content licensed CC BY 4.0 unless stated (attribution required).
- Problems/caveats: (a) vintages differ (e.g. DE E. coli tested 2022: 33,786 in CURRENT vs 33,978 in SDW9) so pin one vintage; (b) the year 2025 column in dataset 2080 contains data (N>0 in ~886 country-pathogen-drug cells) and 2024 too: verify against the ECDC release notes before treating as final; (c) `CURRENT` is stale (ends 2023); (d) early years (2000-2004) have few countries; (e) empty value with N=0 means no data, not zero; (f) S/I/R definitions changed (EUCAST 2019 "I" = increased exposure).

## 2. ESAC-Net consumption: NOT obtainable programmatically
- Not in the Atlas (dataset prefixes listed from GetDatasets contain no AMC/consumption topic; only AMR, FWD, HAI*, STI etc.).
- ECDC page https://www.ecdc.europa.eu/en/antimicrobial-consumption/surveillance-and-disease-data/database (saved as `esac_net/page.html`) states the AMC dashboard is at `https://amc.ecdc.europa.eu/` (migrated to a new platform Nov 2026, data 1997 onward, DDD/1000 inh/day and tonnes, community+hospital, by ATC group/AWaRe). That host (and `antibiotic.ecdc.europa.eu`) is BLOCKED (proxy 403). No xlsx/csv link on the ECDC page. Search page on www.ecdc.europa.eu returned 403/429 (rate-limit).
- Fallbacks in hand: WHO GLASS-AMC (section 3; 98 countries incl. EU states, 2016-2024, total DDD/1000/day and AWaRe shares only, not ATC group) and ResistanceMap use (section 4; 2000-2023 total, IQVIA-based).
- Action for a human: export from amc.ecdc.europa.eu manually, or request via ESAC-Net[at]ecdc.europa.eu.

## 3. WHO GHO OData API: WORKS
- `https://ghoapi.azureedge.net/api/Indicator` (3094 indicators) and `https://ghoapi.azureedge.net/api/<IndicatorCode>` (follows `@odata.nextLink`). Script `fetch_who_gho.py`.
- Relevant indicators downloaded: `AMR_INFECT_MRSA` (MRSA share of S. aureus bloodstream infections, %; 499 rows, 101 countries, 2016-2023), `AMR_INFECT_ECOLI` (E. coli BSI resistant to 3GC, %; 506 rows, 100 countries, 2016-2023; this is SDG 3.d.2), `GLASSAMC_TC` (total antibacterial DDD/1000/day; 600 rows, 98 countries, 2016-2024), `GLASSAMC_AWARE` (AWaRe Access/Watch/Reserve/Other shares, 2400 rows), `GLASSAMC_GPW13_T4B`, WHO-GASP gonorrhoea resistance (`GASP*`, 2009-2022, 103 countries; proportion and number tested by antibiotic via Dim1), `TB_drs_rr_prct`. `AMR_GI_001-003` exist but return 0 rows (removed).
- Limits: no tested-isolate counts for the BSI indicators, only the %; Value column is a string (some with CI), NumericValue also given, Low/High present; Dim1 empty for the BSI indicators. No other GLASS-AMR indicators (e.g. K. pneumoniae, carbapenems) exist in GHO.
- Licence: WHO copyright page https://www.who.int/about/policies/publishing/copyright (CC BY-NC-SA 3.0 IGO for WHO publications; GHO data terms not separately confirmed: check before redistribution).

## 4. ResistanceMap (One Health Trust): PARTIAL, terms-limited
- Site JS calls `POST https://resistancemap.onehealthtrust.org/getData.php` with form fields; an `accessvariable` token is embedded in the public page JS (not a user credential; read from the page by the script). Use: `abxId=-99, charttype=map, page=use, defaultValues=true, units=DDD, year=Y, accessvariable=<token from AntibioticUse.php>` returns JSON `[{year}, [{value, CountryName, ISO3, Year, Sector}...]]`. Resistance page: same endpoint with `page=resistance, orgId, abxId, data=map` (token on AntibioticResistance.php); trend/chart variants take countryId lists. Probe script removed (2026-12-03) because the terms of use restrict use to informational purposes; ResistanceMap was not used.
- Downloaded: only the all-antibiotics use map per year 2000-2023 (1,686 rows, 77 countries; 66-76 countries/year; value unit unverified, probably DDD per 1000 inhabitants per year (e.g. 12502 for Algeria 2023; check the methodology page), sector Retail / Hospital / Hospital-Retail mixed by country). No per-class use, no resistance, no animal data fetched (kept request count minimal, 30 calls, 1.5 s spacing).
- No download button or documented API. Terms (https://resistancemap.onehealthtrust.org/termsandconditions.php): "intended for informational and educational purposes and may only be used for these purposes. One Health Trust retains all copyrights." No explicit open licence, so redistribution is unclear; ask surveillance@OneHealthTrust.org before bulk scraping or publishing derived data. I did not bulk-harvest resistance/per-class data for that reason.

## 5. Our World in Data: WORKS
- `https://ourworldindata.org/grapher/<slug>.csv?v=1&csvType=full&useColumnShortNames=false`; discovery via `https://ourworldindata.org/api/search?q=...`. Script `fetch_owid.py`. 11 CSVs saved: antibiotic consumption rate (WHO GLASS, DDD/1000/day, 2016+), usage by AWaRe category, E. coli 3GC and S. aureus methicillin resistance BSI shares (WHO, 2016+), GLASS BSI by pathogen, tested counts, livestock use (EMA ESVAC Europe 2010+; Mulchandani 2023; WOAH), children antibiotic use (DHS/MICS). All OWID series are re-publications of the WHO/EMA data (largely duplicates of section 3), useful for the animal sector. `global-deaths-from-infections-attributable-to-antimicrobial-resistance` returned 403 (not saved).
- Licence: OWID grapher data generally CC BY 4.0, but underlying provider terms apply (not machine-confirmed here).

## 6. CDC data.cdc.gov (Socrata): WORKS, US only
- Catalog: `https://data.cdc.gov/api/catalog/v1?q=...` works (`api.us.socrata.com` is blocked). Relevant: `7wz3-n6um` NHSN AMR 2011-2025 (2.6M rows; saved national + all-event-types subset: 46,980 rows, 29 phenotypes, isolates_tested/resistant_isolates/percent_resistant) and `533q-q3rp` ARPSP IQVIA antibiotic use 2019-2024 (1,864 rows, 52 locations by state, class x age x sex rate). Others are NNDSS notifiable tables and NHSN HAI SIR (not AMR).
- Fetch: `https://data.cdc.gov/resource/<id>.csv?$where=...&$limit=...` (script `fetch_cdc.py`). No licence field in view metadata (licenseId None); US government open data.
- Limitation: single country (US) with states, not usable as an international panel.

## Files saved

| source | file | bytes | rows | sha256 |
|---|---|---|---|---|
| ecdc_atlas | ears_net_current_amr_yearly.csv | 11877219 | 89775 | `d441b6ec63451470f36c869b4eea4d6864e39e1b72bc84e12b97f322f996b6f4` |
| ecdc_atlas | ears_net_2025_amr_yearly_sdw9.csv | 12576513 | 94867 | `644176b2081b935efd3b65a52379a9f4d1995e896d2910242392e582411399cf` |
| ecdc_atlas | datasets.json | 111783 |  | `ec0305c0ee5f850b6ee93a6b4bbfa76250c14705b864f42b0d93b6c7f83c82d1` |
| ecdc_atlas | pops.json | 4058 |  | `3e139327d753d63a7868aaae28119810e70fcdb47c8ff072749b7e81148a748c` |
| ecdc_atlas | ecdc.js | 217532 |  | `9c948ce4cd44de7e7a088449ea65b9f97b3fa8fdbc877bde44b4ad26f85efe5f` |
| ecdc_atlas | initParams.js | 1634 |  | `068d4f6931bc6a7a69fc342d85b9a8e9ec8e507a2f38c3886b2f1ee35597c818` |
| esac_net | page.html | 87942 |  | `446a8e927854f4ecfc4ee83faa7b67775872acbbb22465fb6142e361cfe79ff0` |
| resistancemap | use_all_antibiotics_map_by_year.csv | 76740 | 1686 | `72dc7333c951e47343220dc2df3522da7353d723aa6379564a5a7361d683f6c9` |
| resistancemap | use_all_antibiotics_map_by_year.json | 231844 | 1686 | `86d609317619bda9d6dd2db1b973d1a709b983110369fcf972b017098f135da9` |
| resistancemap | use_map_2023.json | 6832 | 2 | `78fec92a30ba5380249beb4c2030f851ccc2de4cb611657399cb4af534535c2f` |
| resistancemap | terms.html | 21860 |  | `be192822486f7a2235d5ff7cc6399b8b46fbb14a2cf4bd124c70db4db18de6cc` |
| cdc_socrata | nhsn_amr_national_all_event_types.csv | 12402576 | 46980 | `7b8679711c71a7f8705d6344afed9bef73737a970dfa136cdccdf8395454d07c` |
| cdc_socrata | arpsp_iqvia_antibiotic_use.csv | 133916 | 1864 | `8aebe470ff977cc9dc194863346f6061461f7ffae0d6aa7a61ae388b0404afd9` |
| who_gho | indicators_all.json | 414550 | 3094 | `b97df18a4474504b93a0c1008d9fa87d1b3d015373d5277df0dd92151f7fd872` |
| who_gho | AMR_INFECT_ECOLI.csv | 173832 | 506 | `7b28f13a6aedeb31be8d12cb7ebcbe409043b3b095e92b1d7b217975404f614f` |
| who_gho | AMR_INFECT_MRSA.csv | 154245 | 499 | `5391e5e55dd7acf6d98fb0fffd28a503d5919eee572d6a6d38f097b029fe8039` |
| who_gho | GASPRSAZM.csv | 45076 | 493 | `c952fcae2822761eb4e80add9f08ad8de47aac4afa3c04902aada3f04e65f43b` |
| who_gho | GASPRSCFM.csv | 29444 | 322 | `bca95a56765110a62e13cdb954c47a2493fbccfa6645c609ca27bf27c8d1b477` |
| who_gho | GASPRSCIP.csv | 51610 | 543 | `3f46176a2cf0c4ec1713e576ae82a41e3ea44224d8494cecc586f389886c8bb7` |
| who_gho | GASPRSCRO.csv | 50995 | 568 | `fb8434d602ac692911c73dd7c6e1e262f67be0e0ed7f7c238664ffd71408d63e` |
| who_gho | GASPRSESC.csv | 48101 | 527 | `00aba379196c069fd24de56ddab62aad87e22c7738ebcbe39234b70cf29cb442` |
| who_gho | GASPTIAZM.csv | 44032 | 493 | `ba12ca6151ff54cd6a528aa0ac582f65abc0aab0c0994ce1974beb0934a7ae04` |
| who_gho | GASPTICFM.csv | 29498 | 322 | `0bbb3204777d697d8b9a3869107c7450a10d93ae2cb597e35bff7eba9a977f35` |
| who_gho | GASPTICIP.csv | 49590 | 543 | `0e22f64037553b6961dce8606c12cc7dca5099e18f4b0e8cf2647b70eabd4de2` |
| who_gho | GASPTICRO.csv | 51795 | 568 | `42b0bafe9024a11f7c6715253a2140f5cebad4f43fa1efcc6a63f2896536e88e` |
| who_gho | GASPTIESC.csv | 47614 | 527 | `74f36d0e42bf0b694571288e477ebc4a5f04d1fd2a8c1abd2e17ffbf3b813435` |
| who_gho | GASP_ISOLATESDSR_PROPORTION.csv | 436850 | 2713 | `5e176864a8738e9029ea8b8c0cc6d345354ed393bf9492ee02b717d933132e06` |
| who_gho | GASP_ISOLATESTESTED_NUMBER.csv | 434303 | 2713 | `c4059966831b21692a6e6b76da3cde8223e03b7c5cf62955b9c8f10edb6121b7` |
| who_gho | GLASSAMC_AWARE.csv | 431432 | 2400 | `7f5613456e75b878549541d88e5c22d492cf5bc3ac6f0f967a024fe1dc500bb8` |
| who_gho | GLASSAMC_GPW13_T4B.csv | 62313 | 600 | `584708afa9100728ddf06d85b4e25b91bd570254990bc607f3d6e5730d4def58` |
| who_gho | GLASSAMC_TC.csv | 64026 | 600 | `882efad85f68dc58d866cdec62c2a7f4eb72806fd9cb203f78e1964a7907043b` |
| who_gho | TB_drs_rr_prct.csv | 3838 | 22 | `fe8eee45a46e9e82bef8fc35a6f81108278d59e5656b6fcc836741ad6e4b442d` |
| owid | antibiotic-consumption-rate.csv | 11305 | 414 | `98c24018ebaa63fac9ebe876aa7abfc6ca6d0c4c5a477dea83e7aee69c5cd5dc` |
| owid | antibiotic-usage-by-surveillance-category-stacked.csv | 23911 | 414 | `5c80b6fa11d974d6ef4344c501c2a91fcd307c8829663de09a979a7a1af25322` |
| owid | antibiotic-usage-in-children.csv | 59538 | 2527 | `b73718d592e311aee6bfb0544848d95218de42d85a30ef39cc1b7f36fdc44093` |
| owid | antibiotic-usage-in-livestock.csv | 5515 | 192 | `7ea12b2bdc4e3bd1e25aa685ea22a096403a49dea65b0edccf4850cd92d1f79b` |
| owid | antibiotic-use-in-livestock-in-europe.csv | 10197 | 372 | `d7620ffca433f0c022d344d1b7fc974de7ffebfc3883b81c5347781deff11dd6` |
| owid | antibiotic-use-livestock-per-kg.csv | 1154 | 40 | `34ad050f9ed26d3fbd5fdeb3b3fae6d0ac822a5543cd3796fea3b00b71fb0c19` |
| owid | global-antimicrobial-resistance-and-use-surveillance-system-glass-by-pathogen.csv | 24564 | 577 | `f4cbcbe186aa92601ea361f09d76a4bc57229c305b884234df0518c1d0f6aa72` |
| owid | number-of-infections-tested-for-antibiotic-susceptibility.csv | 3061 | 56 | `8de2058fca32e08da71469e6b3f1c3883ddae3139a1c6a2d50d51555a86dea93` |
| owid | sales-antibiotics-livestock-europe.csv | 9997 | 368 | `843f3c7321d23ca45f1d62b51896ca1684168daa0a16b844f9bb56fac944636e` |
| owid | share-of-e-coli-bloodstream-infections-due-to-antimicrobial-resistant-bacteria.csv | 14196 | 505 | `10b187ccf5cab3b3f467f550a2353963af1c00245e6ed7fe4579e0be21888577` |
| owid | share-of-s-aureus-bloodstream-infections-that-are-resistant-to-antibiotics.csv | 13756 | 496 | `87656199603814f5e2deb5ca60735aec31a9946e5faffb15883350cf3e5db83c` |
