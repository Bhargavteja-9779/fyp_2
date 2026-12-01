#!/usr/bin/env python3
"""Download ECDC Surveillance Atlas AMR data (EARS-Net) via AtlasService REST. Usage: fetch_ecdc_atlas.py DATASET_ID OUTCSV [HEALTHTOPIC_ID]"""
import sys, json, csv, time, requests
B = "https://atlas.ecdc.europa.eu/public/AtlasService/rest"
ds, out = int(sys.argv[1]), sys.argv[2]
s = requests.Session()
def get(p, **kw):
    r = s.get(f"{B}/{p}", params=kw, timeout=90); r.raise_for_status(); return r.json()
ht = get("GetHealthTopicsForDataset", datasetId=ds)["HealthTopics"]
rows = []
for h in ht:
    pops = get("GetPopulationsForHealthTopicAndDataset", datasetId=ds, healthtopicId=h["Id"])["Populations"]
    for p in pops:
        pl = p["Label"] if isinstance(p, dict) else p
        ms = get("GetIndicatorMeasuresForHealthTopicDatasetAndPopulation", datasetId=ds, healthtopicId=h["Id"], measurePopulation=pl)["Measures"]
        ids = ",".join(str(m["Id"]) for m in ms)
        meta = {m["Id"]: m for m in ms}
        r = s.post(f"{B}/post/GetMeasureResultsForTimePeriodAndGeoLevel",
                   json={"measureIds": ids, "timeCodes": None, "startTimeCode": "1990", "endTimeCodeExcl": "2030", "geoLevel": 2}, timeout=180)
        r.raise_for_status()
        res = r.json()["GetMeasureResultsForTimePeriodAndGeoLevelResult"]["MeasureResults"]
        for x in res:
            m = meta[x["MeasureId"]]
            rows.append(dict(health_topic=h["Code"], population=pl, measure_code=m["Code"], measure_label=m["Label"].strip(), unit=m["Unit"],
                             country=x["GeoCountry"], year=x["TimeCode"], value=x["YValue"], n_denominator=x["N"], n_missing=x["NMissing"], x_value=x["XValue"]))
        print(pl, len(res), flush=True); time.sleep(0.3)
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("rows", len(rows))
