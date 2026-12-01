#!/usr/bin/env python3
import csv, hashlib, os, datetime, json
R = "/home/user/fyp_2/data/raw"
A = "https://atlas.ecdc.europa.eu/public/AtlasService/rest/"
entries = []
def add(src, fn, url): entries.append((src, fn, url))
add("ecdc_atlas","ears_net_current_amr_yearly.csv",A+"GetPopulationsForHealthTopicAndDataset?datasetId=354&healthtopicId=4 + GetIndicatorMeasuresForHealthTopicDatasetAndPopulation + POST post/GetMeasureResultsForTimePeriodAndGeoLevel (script fetch_ecdc_atlas.py 354)")
add("ecdc_atlas","ears_net_2025_amr_yearly_sdw9.csv",A+"same endpoints with datasetId=2080 (script fetch_ecdc_atlas.py 2080)")
add("ecdc_atlas","datasets.json",A+"GetDatasets")
add("ecdc_atlas","pops.json",A+"GetPopulationsForHealthTopicAndDataset?datasetId=354&healthtopicId=4")
add("ecdc_atlas","ecdc.js","https://atlas.ecdc.europa.eu/public/Js/app/ecdc.js")
add("ecdc_atlas","initParams.js","https://atlas.ecdc.europa.eu/public/Js/app/initParams.js")
add("esac_net","page.html","https://www.ecdc.europa.eu/en/antimicrobial-consumption/surveillance-and-disease-data/database")
add("resistancemap","use_all_antibiotics_map_by_year.csv","POST https://resistancemap.onehealthtrust.org/getData.php (page=use,charttype=map,abxId=-99,units=DDD,year=Y)")
add("resistancemap","use_all_antibiotics_map_by_year.json","same")
add("resistancemap","use_map_2023.json","same, year=2023")
add("resistancemap","terms.html","https://resistancemap.onehealthtrust.org/termsandconditions.php")
add("cdc_socrata","nhsn_amr_national_all_event_types.csv","https://data.cdc.gov/resource/7wz3-n6um.csv?$where=source='national' AND event_type='All Infectious Event Type Data'")
add("cdc_socrata","arpsp_iqvia_antibiotic_use.csv","https://data.cdc.gov/resource/533q-q3rp.csv")
add("who_gho","indicators_all.json","https://ghoapi.azureedge.net/api/Indicator")
for fn in sorted(os.listdir(R+"/who_gho")):
    if fn.endswith(".csv"): add("who_gho",fn,"https://ghoapi.azureedge.net/api/"+fn[:-4])
for fn in sorted(os.listdir(R+"/owid")):
    add("owid",fn,"https://ourworldindata.org/grapher/"+fn[:-4]+".csv?v=1&csvType=full&useColumnShortNames=false")
with open("/home/user/fyp_2/data/raw_manifest.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("source,file,url,sha256,bytes,rows,downloaded_utc".split(","))
    for s,fn,u in entries:
        p=f"{R}/{s}/{fn}"; b=open(p,"rb").read()
        if fn.endswith(".csv"): rows=b.count(b"\n")-1 if b.endswith(b"\n") else b.count(b"\n")
        elif fn.endswith(".json"):
            try:
                j=json.loads(b); rows=len(j["value"]) if isinstance(j,dict) and "value" in j else len(j) if isinstance(j,list) else ""
            except Exception: rows=""
        else: rows=""
        ts=datetime.datetime.fromtimestamp(os.path.getmtime(p),datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        w.writerow([s,fn,u,hashlib.sha256(b).hexdigest(),len(b),rows,ts])
