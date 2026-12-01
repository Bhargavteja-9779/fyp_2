"""Loaders for EARS-Net (ECDC Atlas export), ESAC-Net panel and WHO GHO files.

Paths are relative to the repository root. Raw files live in data/raw/ (not in Git) and are
re-created by scripts/get_data.py; derived consumption tables live in data/derived/.
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
EARS_FILE = os.path.join(ROOT, "data", "raw", "ecdc_atlas", "ears_net_2025_amr_yearly_sdw9.csv")
ESAC_PANEL = os.path.join(ROOT, "data", "derived", "esac_exposure_machine.csv")

# pair key -> EARS-Net Atlas "population" string (pre-registered, PREREGISTRATION.md section 5)
PAIRS = {
    "MRSA": "Staphylococcus aureus|Meticillin (MRSA)",
    "3GCREC": "Escherichia coli|Third-generation cephalosporins",
    "CRKP": "Klebsiella pneumoniae|Carbapenems",
    "FQREC": "Escherichia coli|Fluoroquinolones",
    "3GCRKP": "Klebsiella pneumoniae|Third-generation cephalosporins",
    "CRPA": "Pseudomonas aeruginosa|Carbapenems",
    "CRACI": "Acinetobacter spp.|Carbapenems",
    "VREFM": "Enterococcus faecium|Vancomycin",
}
PRIMARY = ["MRSA", "3GCREC", "CRKP"]
SECONDARY = ["FQREC", "3GCRKP", "CRPA", "CRACI", "VREFM"]


def load_ears(path: str = EARS_FILE) -> pd.DataFrame:
    """Return tidy country-year counts: pair, country, year, R, N, p."""
    d = pd.read_csv(path, low_memory=False)
    inv = {v: k for k, v in PAIRS.items()}
    d = d[d["population"].isin(inv)]
    lab = d["measure_label"].astype(str)
    r = d[lab.eq("R - resistant isolates")][["population", "country", "year", "value"]].rename(columns={"value": "R"})
    n = d[lab.eq("Total tested isolates")][["population", "country", "year", "value"]].rename(columns={"value": "N"})
    out = r.merge(n, on=["population", "country", "year"], how="inner")
    out["pair"] = out["population"].map(inv)
    out = out.drop(columns="population")
    out[["R", "N"]] = out[["R", "N"]].astype(float)
    out = out[out["N"] > 0].copy()
    out["p"] = out["R"] / out["N"]
    out["year"] = out["year"].astype(int)
    return out.sort_values(["pair", "country", "year"]).reset_index(drop=True)


ESAC_CLASS = os.path.join(ROOT, "data", "derived", "esac_consumption_panel.csv")
ISO3_TO_ECDC = {"AUT": "AT", "BEL": "BE", "BGR": "BG", "HRV": "HR", "CYP": "CY", "CZE": "CZ", "DNK": "DK", "EST": "EE",
                "FIN": "FI", "FRA": "FR", "DEU": "DE", "GRC": "EL", "HUN": "HU", "IRL": "IE", "ITA": "IT", "LVA": "LV",
                "LTU": "LT", "LUX": "LU", "MLT": "MT", "NLD": "NL", "POL": "PL", "PRT": "PT", "ROU": "RO", "SVK": "SK",
                "SVN": "SI", "ESP": "ES", "SWE": "SE", "ISL": "IS", "NOR": "NO", "GBR": "UK", "LIE": "LI"}


def load_gdp() -> pd.DataFrame:
    """ln GDP per capita (PPP, constant international $; World Bank via Our World in Data)."""
    d = pd.read_csv(os.path.join(ROOT, "data", "raw", "owid", "gdp_pc_worldbank.csv"))
    d = d[d["code"].isin(ISO3_TO_ECDC)].copy()
    d["country"] = d["code"].map(ISO3_TO_ECDC)
    d["lgdp"] = np.log(d["ny_gdp_pcap_pp_kd"])
    return d[["country", "year", "lgdp"]]


def load_esac(path: str | None = None, indicator: str = "J01_total") -> pd.DataFrame:
    """Return country, year, ddd (DDD per 1000 inhabitants per day) for one ESAC-Net indicator.
    J01 total/community/hospital come from the machine-readable exposure file; class-level
    indicators (e.g. J01D_community) from the newest-vintage panel (all from xlsx annexes)."""
    if path is None:
        path = ESAC_PANEL if indicator in ("J01_total", "J01_community", "J01_hospital") else ESAC_CLASS
    d = pd.read_csv(path)
    d = d[d["indicator"] == indicator].copy()
    d = d.rename(columns={"country_code": "country", "value": "ddd"})
    d["year"] = d["year"].astype(int)
    d["ddd"] = pd.to_numeric(d["ddd"], errors="coerce")
    d = d.dropna(subset=["ddd"])
    d = d[d["ddd"] > 0]
    keep = ["country", "year", "ddd"] + [c for c in ("flag",) if c in d.columns]
    return d[keep].sort_values(["country", "year"]).reset_index(drop=True)


def synthetic_panel(n_countries: int = 12, years=range(2005, 2025), seed: int = 0) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Synthetic EARS-like counts and ESAC-like consumption for quick mode and unit tests.

    The data-generating process is known (beta_cum = 0.5 on log consumption, lags 0-2 equally weighted)
    so tests can check estimator recovery. Not real data; never used for reported results.
    """
    rng = np.random.default_rng(seed)
    years = list(years)
    rows_c, rows_r = [], []
    for i in range(n_countries):
        c = f"S{i:02d}"
        level = rng.normal(np.log(18), 0.3)
        lx = level + np.cumsum(rng.normal(0, 0.05, len(years)))
        for t, y in enumerate(years):
            rows_c.append({"country": c, "year": y, "ddd": float(np.exp(lx[t]))})
        alpha = {k: rng.normal(-2.0, 0.6) for k in PAIRS}
        for k in PAIRS:
            for t, y in enumerate(years):
                if t < 2:
                    continue
                eta = alpha[k] + 0.02 * (y - 2005) + 0.5 / 3 * (lx[t] + lx[t - 1] + lx[t - 2] - 3 * level)
                n = int(rng.integers(80, 1500))
                p = 1 / (1 + np.exp(-(eta + rng.normal(0, 0.05))))
                rows_r.append({"pair": k, "country": c, "year": y, "R": float(rng.binomial(n, p)), "N": float(n)})
    ears = pd.DataFrame(rows_r)
    ears["p"] = ears["R"] / ears["N"]
    return ears, pd.DataFrame(rows_c)
