# Data and code licences

- Code (src/, scripts/, run_all.py, tests/): MIT licence (LICENSE).
- EARS-Net and ESAC-Net data and the derived tables in data/derived/ built from them: © European Centre for Disease
  Prevention and Control, reused under CC BY 4.0 (https://www.ecdc.europa.eu/en/copyright). Attribution: ECDC.
  ESAC-Net values were taken from ECDC annual report tables; source report, table and page are recorded per value.
- Population and GDP series (data/raw/owid, downloaded by scripts/get_data.py; not redistributed): Our World in Data,
  CC BY 4.0, underlying data from the World Bank and the United Nations.
- WHO GLASS indicators from the Global Health Observatory: data/derived/glass_panel_used.csv archives the rows used in
  the release run (WHO attribution). WHO terms of use for redistribution have NOT been confirmed by the authors; if
  they do not permit it, delete this file before public release and rely on scripts/get_data.py (live GHO API),
  noting that GHO data are revised. This file is not covered by the MIT licence.
