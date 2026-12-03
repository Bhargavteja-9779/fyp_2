#!/usr/bin/env python3
"""C.6: re-download every public input and check SHA-256 against data/checksums.sha256.

  python scripts/get_data.py            # download missing files, verify checksums
  python scripts/get_data.py --record   # (maintainers) write current checksums

Inputs
- EARS-Net: ECDC Surveillance Atlas dataset 2080 ("2025.AMR.YEARLY.SDW9"), CC BY 4.0
  -> data/raw/ecdc_atlas/ears_net_2025_amr_yearly_sdw9.csv
- WHO GHO (GLASS): AMR_INFECT_MRSA, AMR_INFECT_ECOLI, GLASSAMC_TC -> data/raw/who_gho/<code>.csv
- ESAC-Net consumption: transcribed from ECDC annual epidemiological reports; the derived table
  data/derived/esac_consumption_panel.csv is versioned in Git (CC BY 4.0, ECDC attribution) and can be
  rebuilt with scripts/esac/ (see data/derived/ESAC_EXTRACTION_REPORT.md).
A file that cannot be downloaded is reported as a HUMAN BLOCKER with its expected path.
"""
import hashlib
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMS = os.path.join(ROOT, "data", "checksums.sha256")
FILES = {
    "data/raw/ecdc_atlas/ears_net_2025_amr_yearly_sdw9.csv":
        [sys.executable, "scripts/probe/fetch_ecdc_atlas.py", "2080", "data/raw/ecdc_atlas/ears_net_2025_amr_yearly_sdw9.csv"],
    "data/raw/who_gho/AMR_INFECT_MRSA.csv": None,
    "data/raw/who_gho/AMR_INFECT_ECOLI.csv": None,
    "data/raw/who_gho/GLASSAMC_TC.csv": None,
    "data/raw/owid/gdp_pc_worldbank.csv": ["curl", "-s", "-o", "data/raw/owid/gdp_pc_worldbank.csv",
                                          "https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv?v=1&csvType=full&useColumnShortNames=true"],
    "data/raw/owid/population.csv": ["curl", "-s", "-o", "data/raw/owid/population.csv",
                                     "https://ourworldindata.org/grapher/population.csv?v=1&csvType=full&useColumnShortNames=true"],
}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_gho(code):
    import csv

    import requests
    url, rows = f"https://ghoapi.azureedge.net/api/{code}", []
    while url:
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        j = r.json()
        rows += j["value"]
        url = j.get("@odata.nextLink")
    cols = ["Id", "IndicatorCode", "SpatialDimType", "SpatialDim", "TimeDimType", "TimeDim", "Dim1Type", "Dim1",
            "Dim2Type", "Dim2", "Dim3Type", "Dim3", "DataSourceDimType", "DataSourceDim", "Value", "NumericValue",
            "Low", "High", "Comments", "Date"]
    out = os.path.join(ROOT, "data", "raw", "who_gho", f"{code}.csv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    record = "--record" in sys.argv
    for sub in ("ecdc_atlas", "who_gho", "owid"):
        os.makedirs(os.path.join(ROOT, "data", "raw", sub), exist_ok=True)
    blockers = []
    for rel, cmd in FILES.items():
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            try:
                if cmd:
                    subprocess.run(cmd, cwd=ROOT, check=True)
                else:
                    fetch_gho(os.path.basename(rel)[:-4])
            except Exception as e:  # network/credential problem -> human blocker
                blockers.append(f"{rel}: {e}")
    expected = {}
    if os.path.exists(SUMS):
        for line in open(SUMS):
            h, p = line.split()
            expected[p] = h
    lines, bad = [], []
    for rel in list(FILES) + ["data/derived/esac_consumption_panel.csv", "data/derived/esac_exposure_machine.csv",
                              "data/derived/glass_panel_used.csv"]:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        h = sha(path)
        lines.append(f"{h}  {rel}")
        if rel in expected and expected[rel] != h:
            bad.append(rel)
    # WHO GHO and OWID are live, revised sources: a mismatch there is expected; the GLASS rows used in the
    # release run are archived in data/derived/glass_panel_used.csv and used if raw files are absent.
    if record:
        open(SUMS, "w").write("\n".join(lines) + "\n")
        print(f"recorded {len(lines)} checksums")
    for b in bad:
        print("CHECKSUM MISMATCH", b, "(source revised? see data/DATASETS.md)")
    for b in blockers:
        print("HUMAN BLOCKER: could not obtain", b)
    print(f"get_data: {len(lines)} files present, {len(bad)} mismatches, {len(blockers)} blockers")
    return 1 if (bad or blockers) else 0


if __name__ == "__main__":
    sys.exit(main())
