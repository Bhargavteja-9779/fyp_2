#!/usr/bin/env python3
"""Build ESAC-Net country-year panel from ECDC annual epidemiological reports.
Run:  python3 -I scripts/esac/build_dataset.py
Inputs: data/raw/esac_net_reports/*  (PDF text tables, xlsx annexes) and scripts/esac/manual/*.txt
        (hand transcriptions of image-only PDF tables; every transcription is cross-checked where an xlsx/text source exists).
Outputs: data/derived/esac_consumption_long.csv, esac_consumption_panel.csv, esac_not_reported.csv,
         esac_source_crosscheck.csv, esac_vintage_differences.csv (+ summary json used by the report script)."""
import sys, os, glob, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from esac_lib import *

RAW="/home/user/fyp_2/data/raw/esac_net_reports/"
MAN=os.path.join(os.path.dirname(os.path.abspath(__file__)),"manual")
OUT="/home/user/fyp_2/data/derived/"
U="DDD/1000inh/day"
rows=[]; notrep=[]
PRIO={"xlsx":0,"pdf_text":1,"image_transcription":2}   # preference when two extractions of the same report disagree/duplicate

def add(recs, nr, kind):
    for r in recs: r["_kind"]=kind
    rows.extend(recs); notrep.extend([(t+(kind,)) if len(t)==4 else t+(kind,) for t in nr])

# ---- xlsx annexes (preferred) ----
XL={2022:"antimicrobial-resistance-ESAC-Net-report-downloadable-tables-2022.xlsx",
    2021:"ESAC-Net_report_2021_downloadable_tables.xlsx",
    2020:"Annex_1_ESAC-Net_report_2020_downloadable_tables.xlsx",
    2019:"2020-11-14-ESAC-Net_report_2019_downloadable_tables.xlsx",
    2018:"ESAC-Net_report_2018_downloadable_tables.xlsx"}
sheetlog={}
for ry,f in XL.items():
    import zipfile
    if not os.path.exists(RAW+f) or not zipfile.is_zipfile(RAW+f): print("missing/invalid",f); continue
    r,n,log=parse_annex_xlsx(RAW+f,ry,f); add(r,n,"xlsx"); sheetlog[ry]=[l[:3] for l in log]

# ---- PDF text tables ----
P21=RAW+"ESAC-Net_AER_2021_final-rev.pdf"
for pg,ind,tab in [(7,"J01_total","Table 1"),(12,"J01_community","Table 3"),(17,"J01_hospital","Table 6")]:
    r,n=parse_year_table_text(P21,pg,list(range(2012,2022)),ind,U,2021,os.path.basename(P21),tab,
        footnotes={"a":"Finland: data include consumption in remote primary healthcare centres and nursing homes"}); add(r,n,"pdf_text")
P25=RAW+"ESAC-Net-AER-2025.pdf"
for pg,ind,tab,yrs,unit in [(7,"J01_total","Table 3",range(2019,2026),U),(8,"Access_pct_total","Table 4",range(2019,2026),"% of AWaRe consumption"),
                            (11,"J01_community","Table 6",range(2021,2026),U),(14,"J01_hospital","Table 8",range(2021,2026),U)]:
    r,n=parse_year_table_text(P25,pg,list(yrs),ind,unit,2025,os.path.basename(P25),tab); add(r,n,"pdf_text")
P12=RAW+"antimicrobial-consumption-europe-esac-net-2012.pdf"
ov={2008+k:158.2+30.93*k for k in range(5)}   # header text is left-aligned; data-column centres measured from data tokens
fn12={"a":"footnote (a) of Table: country reported no data for some years (Croatia 2008-2011, Romania 2008/2010, Slovakia 2010) or Finland hospital incl. remote primary care/nursing homes",
      "b":"footnote (b): Spain/Romania reported reimbursement data (not incl. non-reimbursed courses) or Portugal hospital = public hospitals only",
      "c":"footnote (c): Hungary/Poland/Romania changed data type between 2008 and 2012 (reimbursement vs sales)"}
for pg,ind,tab in [(25,"J01_community","Table 3.3"),(68,"J01_hospital","Table 4.2")]:
    r,n=parse_year_table_text(P12,pg,list(range(2008,2013)),ind,U,2012,os.path.basename(P12),tab,star_drop="total-care data (incl. hospital) shown in community table",footnotes=fn12,cols_override=ov); add(r,n,"pdf_text")

P14=RAW+"Surveillance-antimicrobial-consumption-Europe-ESAC-Net-2013-14.pdf"
if os.path.exists(P14) and open(P14,"rb").read(4)==b"%PDF":
    yrs=list(range(1997,2015))
    fn14={"a":"footnote (a): Croatia uploaded historical data for 2000-2009 (community) / Finland hospital data include remote primary care and nursing homes","b":"footnote (b): Spain reimbursement data (community) / Portugal public hospitals, population adjusted (hospital)"}
    for pg,ind,tab,rowname in [(87,"J01_community","Table A1","Netherlands"),(88,"J01_hospital","Table A2","Luxembourg")]:
        ov14=data_columns_from_row(P14,pg,rowname,yrs)
        r,n=parse_year_table_text(P14,pg,yrs,ind,U,2014,os.path.basename(P14),tab,star_drop="total-care data (incl. hospital) shown in community table",footnotes=fn14,cols_override=ov14); add(r,n,"pdf_text")

# ---- manual transcriptions of image-only tables ----
MANUAL=[("aer2019_t1","ESAC-Net AER 2019","AER-2019-Antimicrobial-consumption.pdf"),
        ("aer2019_t3","","AER-2019-Antimicrobial-consumption.pdf"),("aer2019_t6","","AER-2019-Antimicrobial-consumption.pdf"),
        ("aer2022_t1","","AER-antimicrobial-consumption_2022.pdf"),("aer2022_t3","","AER-antimicrobial-consumption_2022.pdf"),("aer2022_t6","","AER-antimicrobial-consumption_2022.pdf"),
        ("aer2023_t2","","ESAC-Net_report-2023.pdf"),("aer2023_t3","","ESAC-Net_report-2023.pdf"),("aer2023_t4","","ESAC-Net_report-2023.pdf"),("aer2023_t6","","ESAC-Net_report-2023.pdf"),
        ("aer2024_t2","","ESAC-Net-AER-2024_rev2.pdf"),("aer2024_t3","","ESAC-Net-AER-2024_rev2.pdf"),("aer2024_t4","","ESAC-Net-AER-2024_rev2.pdf"),("aer2024_t6","","ESAC-Net-AER-2024_rev2.pdf")]
for stem,_,src in MANUAL:
    r,n=parse_manual(os.path.join(MAN,stem+".txt"),src); add(r,n,"image_transcription")
# 2019/2022 class tables transcribed from images are used only as cross-checks (see crosscheck script), not emitted.

df=pd.DataFrame(rows)
# xlsx annexes of AER 2018/2019 (community J01, 1997-2018/2019) carry no '*' markers, but the printed tables mark total-care
# cells with '*'.  Cells starred in the printed AER 2019 Table 3 / 2013-14 Table A1 / 2012 Table 3.3 are relabelled as total-care.
star=set()
for t in notrep:
    if len(t)==6 and t[2]=="J01_community" and "total" in str(t[4]):
        k=t[0]; code=CC.get(k) or CC.get(str(k).replace(" ","_"))
        if code: star.add((code,int(t[1])))
m=(df["_kind"]=="xlsx")&(df["indicator"]=="J01_community")&(df["source_report_year"].isin([2018,2019]))&df.apply(lambda r:(r["country_code"],int(r["year"])) in star,axis=1)
print("xlsx community cells relabelled as total-care:",int(m.sum()))
df.loc[m,"indicator"]="J01_total"
df.loc[m,"flag"]=df.loc[m,"flag"].astype(str).str.replace("nan","").str.strip("; ")+"; total-care data (community+hospital) - cell carries '*' (total care) in the printed community table of the AER 2019 / 2013-14 / 2012 reports; xlsx has no marker"
df=df[df["indicator"]!="Reserve_pct_hospital"].copy()   # not requested; mixed definitions across annexes
df["_prio"]=df["_kind"].map(PRIO)

# ---- static footnote flags printed in the reports (appended to flag) ----
def sector(ind): return "access" if ind.startswith("Access") else "total" if ind.endswith("_total") else ("community" if ind.endswith("_community") else ("hospital" if ind.endswith("_hospital") else "other"))
RULES=[ # (report_years, sectors, countries, year_pred, text)
 ({2021,2022},{"total","community","hospital"},{"LU"},lambda y:y>=2020,"Luxembourg changed data collection process in 2020 (printed report footnote)"),
 ({2022},{"hospital"},{"LU"},lambda y:y>=2022,"Luxembourg hospital data process changed 2022 (printed footnote)"),
 ({2023},{"total","community","hospital"},{"EL","LU"},lambda y:True,"Greece/Luxembourg changed data collection process during the period (printed footnote)"),
 ({2024},{"total"},{"CZ","EL"},lambda y:True,"Czechia/Greece changed data collection process during the period (printed footnote)"),
 ({2024},{"community"},{"EL"},lambda y:True,"Greece changed data collection process (printed footnote)"),
 ({2024},{"hospital"},{"CZ","LU"},lambda y:True,"Czechia/Luxembourg changed data collection process (printed footnote)"),
 ({2025},{"total"},{"CZ","EL","LU"},lambda y:True,"Czechia/Greece/Luxembourg changed data collection process (printed footnote)"),
 ({2025},{"community"},{"CZ","EL"},lambda y:True,"Czechia/Greece changed data collection process (printed footnote)"),
 ({2025},{"hospital"},{"CZ","LU"},lambda y:True,"Czechia/Luxembourg changed data collection process (printed footnote)"),
 ({2024,2025},{"total","community"},{"SE"},lambda y:y==2022,"Sweden 2022: externally provided aggregated data (printed footnote)"),
 ({2024},{"total","community","hospital"},{"DK"},lambda y:y==2024,"Denmark 2024: external data used (printed footnote)"),
 ({2025},{"hospital"},{"LI"},lambda y:True,"Liechtenstein: single small primary-care hospital (~35-40% of residents' hospital care)"),
 ({2018,2019,2020,2021,2022,2023,2024,2025},{"hospital"},{"FI"},lambda y:True,"Finland hospital data include remote primary care centres and nursing homes (printed footnote)"),
 ({2019,2024,2025},{"hospital"},{"PT"},lambda y:True,"Portugal hospital data = public hospitals only (2024/25: mainland only) (printed footnote)"),
 ({2018,2019,2020,2021,2022},{"total","community","hospital"},{"ES"},lambda y:y<=2015,"Spain reported reimbursement data until 2015, sales data from 2016 (printed footnote)"),
 ({2012},{"community"},{"ES"},lambda y:True,"Spain reimbursement data (printed footnote)"),
 ({2019},{"total","community","hospital"},{"UK"},lambda y:y==2019,"UK 2019: England, Northern Ireland and Scotland only (printed footnote)"),
 ({2024},{"total","community","hospital"},{"IE","NO"},lambda y:y==2024,"Ireland/Norway: incomplete long-term care facility data in 2024 (printed Table 1)"),
 ({2025},{"access"},{"IS"},lambda y:True,"SUSPECT: Iceland Access-% row in the 2025 report is identical to the Ireland row in the same table (probable publication error)"),
 ({2024},{"total","community","hospital"},{"NL"},lambda y:y==2024,"Netherlands: no long-term care facility data in 2024 (printed Table 1)"),
 ({2025},{"total","community","hospital"},{"IE","RO","LI"},lambda y:y==2025,"No long-term care facility data included in 2025 (printed Table 1)"),
]
def extra(row):
    s=sector(row["indicator"]); out=[]
    for rys,secs,ccs,pred,txt in RULES:
        if row["source_report_year"] in rys and s in secs and row["country_code"] in ccs and pred(row["year"]): out.append(txt)
    return out
fl=[]
for _,r in df.iterrows():
    parts=[p for p in str(r["flag"]).split("; ") if p and p!="nan"]+extra(r)
    fl.append("; ".join(dict.fromkeys(parts)))
df["flag"]=fl

# ---- resolve duplicate extractions of the same report vintage ----
key=["country_code","year","indicator","source_report_year"]
cross=[]
for k,g in df.groupby(key):
    if len(g)>1:
        v=g.sort_values("_prio")
        for _,o in v.iloc[1:].iterrows():
            cross.append(dict(country_code=k[0],year=k[1],indicator=k[2],source_report_year=k[3],kept_source=v.iloc[0]["_kind"],kept_value=v.iloc[0]["value"],
                              other_source=o["_kind"],other_value=o["value"],other_table=o["source_table"],abs_diff=abs(v.iloc[0]["value"]-o["value"])))
cross=pd.DataFrame(cross)
df=df.sort_values("_prio").drop_duplicates(key,keep="first")
df=df.drop(columns=["_prio"])
cols=["country_code","country_name","year","indicator","value","unit","flag","source_report_year","source_file","source_table","source_page"]
long=df[cols+["_kind"]].sort_values(["indicator","country_code","year","source_report_year"]).reset_index(drop=True)
long.rename(columns={"_kind":"extraction_method"}).to_csv(OUT+"esac_consumption_long.csv",index=False)
cross.to_csv(OUT+"esac_source_crosscheck.csv",index=False)

# ---- explicit not-reported cells ----
nr=pd.DataFrame(notrep)
nr=nr.iloc[:,:4].copy() if nr.shape[1]>=4 else nr
nr.columns=["country_key","year","indicator","source_report_year"]
def ck(x):
    k=canon_country(str(x)) if not str(x) in NAMES else None
    if k in CC: return CC[k]
    if k in AGG: return AGG[k][0]
    return x
nr["country_code"]=nr["country_key"].map(lambda x: CC.get(x) or (AGG[x][0] if x in AGG else x))
nr=nr[["country_code","year","indicator","source_report_year"]].drop_duplicates()
nr.to_csv(OUT+"esac_not_reported.csv",index=False)

# ---- panel: newest vintage per country-year-indicator ----
cnt=long[~long.country_code.isin(["EU","EU_EEA","EU_EEA_REPORTED"])].copy()
agg=[]
for k,g in cnt.groupby(["country_code","year","indicator"]):
    g=g.sort_values("source_report_year"); new=g.iloc[-1]
    vals=g.groupby("source_report_year")["value"].last()
    agg.append(dict(country_code=k[0],country_name=new["country_name"],year=k[1],indicator=k[2],value=new["value"],unit=new["unit"],flag=new["flag"],
                    source_report_year=new["source_report_year"],source_file=new["source_file"],source_table=new["source_table"],source_page=new["source_page"],
                    n_vintages=len(vals),max_abs_diff_across_vintages=round(float(vals.max()-vals.min()),4) if len(vals)>1 else 0.0,
                    vintages_years=",".join(str(int(a)) for a in vals.index)))
panel=pd.DataFrame(agg).sort_values(["indicator","country_code","year"])
panel.to_csv(OUT+"esac_consumption_panel.csv",index=False)

# ---- vintage differences > 10% ----
dif=[]
for k,g in cnt.groupby(["country_code","year","indicator"]):
    vals=g.groupby("source_report_year")["value"].last()
    if len(vals)<2: continue
    mn,mx=vals.min(),vals.max()
    if mx-mn>0.05+1e-9 and mn>0 and (mx-mn)/mn>0.10:
        dif.append(dict(country_code=k[0],year=k[1],indicator=k[2],min_value=mn,max_value=mx,rel_diff_pct=round(100*(mx-mn)/mn,1),
                        by_report_year="; ".join(f"{int(a)}:{round(v,3)}" for a,v in vals.items())))
dif=pd.DataFrame(dif)
dif.to_csv(OUT+"esac_vintage_differences.csv",index=False)
json.dump({"sheetlog":{str(k):v for k,v in sheetlog.items()},"n_long":len(long),"n_panel":len(panel),"n_dif":len(dif)},open(OUT+"esac_build_summary.json","w"),default=str,indent=1)
print(len(long),len(panel),len(dif),len(cross))

# ---- data sources per country (printed Table 1 of AER 2024 [image, transcribed] and AER 2025 [text]) ----
DS25="""AT R S Yes(C+H)|BE S+R R Yes(C)|BG S S Yes(C+H)|HR R R Yes(C)|CY R S+R Yes(C+H)|CZ S+R S+R Yes(C+H)|DK S S Yes(C+H)|EE S S Yes(C+H)|FI S S Yes(C+H)|FR S S Yes(C+H)|DE R Other Yes(C)|EL S+R S Yes(C+H)|HU S S Yes(C)|IS S S Yes(C)|IE S S Not_included|IT S+R R Yes(C+H)|LV S S Yes(C)|LI ND S+R Not_included|LT S S Yes(H)|LU R S Yes(C)|MT S+R S+R Yes(C)|NL S S Yes(C)|NO S+R S Yes(C)|PL S S Yes(C)|PT R S+R Yes(C)|RO S S+R Not_included|SK S S Yes(C)|SI S+R S+R Yes(C)|ES S+R S+R Yes(C)|SE ND ND ND"""
DS24="""AT R S Yes(C/H)|BE R R Yes(C)|BG S S Yes(C/H)|HR R R Yes(C)|CY R S/R Yes(C/H)|CZ S/R S/R Yes(C/H)|DK S S Yes(C)|EE S S Yes(C/H)|FI S S Yes(C/H)|FR S S Yes(C/H)|DE R Other Yes(C)|EL S/R S Yes(C/H)|HU S S Yes(C)|IS S S Yes(C)|IE S S Partly(C)|IT S/R R Yes(C/H)|LV S S Yes(C)|LI ND ND ND|LT S S Yes(H)|LU R S Yes(C)|MT S/R S/R Yes(C)|NL S S No|NO S/R S Partly(C)|PL S S Yes(C)|PT R S/R Yes(C)|RO S R Yes(C/H)|SK S S Yes(C/H)|SI S/R S/R Yes(C)|ES S/R S/R Yes(C)|SE ND ND ND"""
rows_ds=[]
for ry,blob,src,pg in [(2024,DS24,"ESAC-Net-AER-2024_rev2.pdf (image, transcribed)",6),(2025,DS25,"ESAC-Net-AER-2025.pdf",4)]:
    for it in blob.split("|"):
        cc,c,h,l=it.split(" "); rows_ds.append(dict(country_code=cc,country_name=NAMES[cc],report_year=ry,community_source=c,hospital_source=h,ltcf_inclusion=l,
            legend="S=sales, R=reimbursement, ND=no data; C/H=LTCF in community/hospital sector",source_file=src,source_table="Table 1",source_page=pg))
pd.DataFrame(rows_ds).to_csv(OUT+"esac_data_sources.csv",index=False)
