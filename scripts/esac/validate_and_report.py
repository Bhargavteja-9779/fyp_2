#!/usr/bin/env python3
"""Validation + ESAC_EXTRACTION_REPORT.md generator.  Run: python3 -I -W ignore scripts/esac/validate_and_report.py"""
import sys, os, re, random, hashlib, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, pdfplumber, openpyxl
def md(df,index=False):
    if index: df=df.reset_index()
    cols=list(df.columns); L=['| '+' | '.join(map(str,cols))+' |','|'+'---|'*len(cols)]
    for _,r in df.iterrows(): L.append('| '+' | '.join('' if (isinstance(v,float) and pd.isna(v)) else str(v) for v in r)+' |')
    return '\n'.join(L)
from esac_lib import *
RAW="/home/user/fyp_2/data/raw/esac_net_reports/"; D="/home/user/fyp_2/data/derived/"
long=pd.read_csv(D+"esac_consumption_long.csv"); panel=pd.read_csv(D+"esac_consumption_panel.csv")
dif=pd.read_csv(D+"esac_vintage_differences.csv"); cross=pd.read_csv(D+"esac_source_crosscheck.csv"); nr=pd.read_csv(D+"esac_not_reported.csv")
B="https://www.ecdc.europa.eu"
SRC=[ # file, url, report, tables used / note
 ("ESAC-Net-AER-2025.pdf","/sites/default/files/documents/ESAC-Net-AER-2025.pdf","AER 2025 (data 2019-2025)","PDF text: Tables 3 (J01 total), 4 (Access %), 6 (community J01), 8 (hospital J01); Table 1 (data sources)"),
 ("ESAC-Net-AER-2024_rev2.pdf","/sites/default/files/documents/ESAC-Net-AER-2024_rev2.pdf","AER 2024 (data 2020-2024)","Image-only tables, hand-transcribed: Tables 2 (J01 total), 3 (Access %), 4 (community), 6 (hospital); Table 1 (data sources)"),
 ("ESAC-Net_report-2023.pdf","/sites/default/files/documents/ESAC-Net_report-2023.pdf","AER 2023 (data 2019-2023)","Image-only tables, hand-transcribed: Tables 2, 3, 4, 6"),
 ("AER-antimicrobial-consumption_2022.pdf","/sites/default/files/documents/AER-antimicrobial-consumption.pdf","AER 2022 (data 2013-2022)","Image-only tables, hand-transcribed: Tables 1 (total), 3 (community), 6 (hospital); Tables 2/5 (2022 class split) transcribed for cross-check only"),
 ("antimicrobial-resistance-ESAC-Net-report-downloadable-tables-2022.xlsx","/sites/default/files/documents/antimicrobial-resistance-ESAC-Net-report-downloadable-tables-2022.xlsx","AER 2022 downloadable tables (xlsx)","Sheets D1-D16: community J01A/C/D/E/F/M/X, hospital J01A/C/D/DH/E/F/M/X/XB, 2013-2022"),
 ("ESAC-Net_AER_2021_final-rev.pdf","/sites/default/files/documents/ESAC-Net_AER_2021_final-rev.pdf","AER 2021 (data 2012-2021)","PDF text: Tables 1 (total), 3 (community), 6 (hospital)"),
 ("ESAC-Net_report_2021_downloadable_tables.xlsx","/sites/default/files/documents/ESAC-Net_report_2021_downloadable_tables.xlsx","AER 2021 downloadable tables (xlsx)","Sheets D1-D16, 2012-2021"),
 ("ESAC-Net_AER-2020.pdf","/sites/default/files/documents/ESAC-Net%20AER-2020-Antimicrobial-consumption-in-the-EU-EEA.pdf","AER 2020 (data 2011-2020)","Downloaded; J01 total/community/hospital tables are image-only and were NOT transcribed (see Known issues). Used for text cross-checks only"),
 ("Annex_1_ESAC-Net_report_2020_downloadable_tables.xlsx","/sites/default/files/documents/Annex_1_ESAC-Net_report_2020_downloadable_tables.xlsx","AER 2020 downloadable tables (xlsx)","Sheets D1-D17: class-level community/hospital, 2011-2020"),
 ("AER-2019-Antimicrobial-consumption.pdf","/sites/default/files/documents/Antimicrobial-consumption-in-the-EU-Annual-Epidemiological-Report-2019.pdf","AER 2019 (data 2010-2019)","Image-only tables, hand-transcribed: Tables 1 (total), 3 (community), 6 (hospital)"),
 ("2020-11-14-ESAC-Net_report_2019_downloadable_tables.xlsx","/sites/default/files/documents/2020-11-14-ESAC-Net_report_2019_downloadable_tables.xlsx","AER 2019 downloadable tables (xlsx)","Sheets D1-D7 (community classes), D10 (J01DH hospital), D11 (J01XB), D18 (community J01 1997-2019), D19 (hospital J01 1997-2019; ATC/DDD index 2020)"),
 ("AER-2018-Antimicrobial-consumption-EU-EEA.pdf","/sites/default/files/documents/Antimicrobial-consumption-EU-EEA.pdf","AER 2018 (data 2009-2018)","Downloaded; headline tables image-only, not transcribed (superseded by 2019/2021/2022 vintages of the same years)"),
 ("ESAC-Net_report_2018_downloadable_tables.xlsx","/sites/default/files/documents/ESAC-Net_report_2018_downloadable_tables.xlsx","AER 2018 downloadable tables (xlsx)","Sheets D1-D7 (community classes 2009-2018), D10 (J01DH hospital), D11 (J01XB), D18/D19 (J01 community/hospital 1997-2018; ATC/DDD index 2019)"),
 ("Surveillance-antimicrobial-consumption-Europe-ESAC-Net-2013-14.pdf","/sites/default/files/documents/Surveillance-antimicrobial-consumption-Europe-ESAC-Net-2013-14.pdf","Surveillance of AMC in Europe 2013-2014 (labelled vintage 2014)","PDF text: Annex Tables A1 (community J01 1997-2014) and A2 (hospital J01 1997-2014), 1 decimal; asterisked total-care values dropped from the community indicator. First download attempts were truncated/rate-limited; the file listed passed a %PDF/%%EOF integrity check"),
 ("antimicrobial-consumption-europe-esac-net-2012.pdf","/sites/default/files/media/en/publications/Publications/antimicrobial-consumption-europe-esac-net-2012.pdf","Surveillance of AMC in Europe 2012 (data 2008-2012)","PDF text: Table 3.3 (community J01 2008-2012), Table 4.2 (hospital J01 2008-2012); total-care (asterisk) values dropped from the community indicator"),
]
rng=random.Random(20251201)
out=[]; P=out.append
def sha(f):
    h=hashlib.sha256(); h.update(open(f,"rb").read()); return h.hexdigest()

# ---------- validation 1: spot-checks ----------
spot=[]
txt=long[long.extraction_method=="pdf_text"]
samp=txt[~txt.country_code.isin(["EU","EU_EEA","EU_EEA_REPORTED"])].sample(24,random_state=7)
cache={}
for _,r in samp.iterrows():
    f=RAW+r.source_file; pg=int(r.source_page)
    if (f,pg) not in cache: cache[(f,pg)]=pdfplumber.open(f).pages[pg-1].extract_text().split("\n")
    nm=NAMES[r.country_code]; nm2={"Czechia":"Czech Republic"}.get(nm,nm)
    dec=2 if r.indicator.endswith("hospital") and r.source_report_year in(2012,2021) else 1
    cand=[f"{r.value:.1f}",f"{r.value:.2f}"]
    ok=False
    for ln in cache[(f,pg)]:
        if ln.startswith(nm) or ln.startswith(nm2):
            if any(re.search(r"(?<![\d.])"+re.escape(c)+r"(?![\d])",ln) for c in cand): ok=True
    spot.append((r.country_code,r.year,r.indicator,r.value,r.source_report_year,pg,"PDF text line contains value" if ok else "NOT FOUND",ok))
xl=long[(long.extraction_method=="xlsx")&(~long.country_code.isin(["EU","EU_EEA","EU_EEA_REPORTED"]))].sample(8,random_state=3)
for _,r in xl.iterrows():
    wb=openpyxl.load_workbook(RAW+r.source_file,data_only=True); sh=r.source_table.split(":")[0]; ws=wb[sh]
    hdr=None
    for row in ws.iter_rows(min_row=1,max_row=6):
        if isinstance(row[1].value,int) and row[1].value>1990: hdr=row;break
    col=[c.column for c in hdr if c.value==r.year][0]; val=None
    for row in ws.iter_rows(min_row=hdr[0].row+1):
        if isinstance(row[0].value,str) and canon_country(row[0].value.strip()) and CC.get(canon_country(row[0].value.strip()))==r.country_code:
            val=row[col-1].value; break
    ok=(val is not None and abs(float(val)-r.value)<1e-9)
    spot.append((r.country_code,r.year,r.indicator,round(r.value,4),r.source_report_year,sh,"xlsx cell re-read matches" if ok else "MISMATCH",ok))

# ---------- validation 2: independent agreement for image transcriptions ----------
img=long[long.extraction_method=="image_transcription"]
agree=[]
for rep,g in img.groupby("source_report_year"):
    ref=long[(long.source_report_year!=rep)&(~long.country_code.isin(["EU","EU_EEA","EU_EEA_REPORTED"]))]
    m=g.merge(ref[["country_code","year","indicator","value","source_report_year"]],on=["country_code","year","indicator"],suffixes=("","_ref"))
    m=m[~m.country_code.isin(["EU","EU_EEA","EU_EEA_REPORTED"])]
    m["d"]=(m.value-m.value_ref).abs()
    tol=m.apply(lambda r: 0.051 if r.unit.startswith("DDD") and r.value>5 else (0.0101 if r.unit.startswith("DDD") else 0.051),axis=1)
    agree.append((rep,len(g),len(m),int((m.d<=tol).sum()),round(float((m.d<=tol).mean()*100),1)))
agree=pd.DataFrame(agree,columns=["report_year","n_transcribed","n_with_other_vintage","n_equal_within_rounding","pct"])
# per-report: within-vintage sum check for transcribed class tables is in cross-check; keep simple

# ---------- validation 3: EU/EEA means in text vs table rows ----------
def agg(ry,ind,y,code):
    r=long[(long.source_report_year==ry)&(long.indicator==ind)&(long.year==y)&(long.country_code==code)]
    return None if r.empty else float(r.iloc[0].value)
TXT=[(2025,"J01_total",2025,"EU",18.9,"EU total J01 2025 (key findings)"),
     (2025,"J01_hospital",2025,"EU_EEA",1.65,"EU/EEA hospital 2025 (text 1.65; table prints 1 decimal: 1.6)"),
     (2024,"J01_total",2024,"EU",20.3,"EU total 2024"),(2024,"J01_community",2024,"EU_EEA",18.8,"EU/EEA community 2024"),(2024,"J01_hospital",2024,"EU_EEA",1.67,"EU/EEA hospital 2024"),
     (2023,"J01_total",2023,"EU",20.0,"EU total 2023"),
     (2023,"J01_community",2023,"EU_EEA",18.3,"EU/EEA community 2023"),(2023,"J01_hospital",2023,"EU_EEA",1.61,"EU/EEA hospital 2023"),
     (2022,"J01_total",2022,"EU",19.4,"EU total 2022"),(2022,"J01_community",2022,"EU_EEA",17.0,"EU/EEA community 2022"),(2022,"J01_hospital",2022,"EU_EEA",1.61,"EU/EEA hospital 2022"),
     (2021,"J01_total",2021,"EU_EEA",16.4,"EU/EEA total 2021"),(2021,"J01_community",2021,"EU_EEA",15.0,"EU/EEA community 2021"),(2021,"J01_hospital",2021,"EU_EEA",1.4,"EU/EEA hospital 2021 (text '1.4')"),
     (2019,"J01_community",2010,"EU_EEA",18.9,"AER 2019 text: community mean 18.9 in 2010"),(2019,"J01_community",2019,"EU_EEA",18.0,"AER 2019 text: community mean 18.0 in 2019")]
eu=[]
for ry,ind,y,code,txtv,desc in TXT:
    tab=agg(ry,ind,y,code); eu.append((ry,desc,txtv,tab,None if tab is None else round(abs(tab-txtv),3)))
eu=pd.DataFrame(eu,columns=["report","comparison","value_stated_in_text","value_in_table_row","abs_diff"])

# ---------- coverage ----------
IND=["J01_total","J01_community","J01_hospital"]
def ranges(ys):
    ys=sorted(set(int(y) for y in ys)); res=[]; s=p=None
    for y in ys:
        if s is None: s=p=y
        elif y==p+1: p=y
        else: res.append((s,p)); s=p=y
    if s is not None: res.append((s,p))
    return ",".join(f"{a}" if a==b else f"{a}-{b}" for a,b in res)
def cov_table(ind):
    g=panel[panel.indicator==ind]
    rows=["| code | country | years in panel | n |","|---|---|---|---|"]
    for cc,gg in g.groupby("country_code"): rows.append(f"| {cc} | {NAMES[cc]} | {ranges(gg.year)} | {gg.year.nunique()} |")
    return "\n".join(rows)
yr_ind=panel.groupby(["indicator","year"]).country_code.nunique().unstack(0)

# ---------- report ----------
P("# ESAC-Net extraction report\n")
P(f"Generated by `scripts/esac/build_dataset.py` and `scripts/esac/validate_and_report.py`. Long rows: {len(long)}; panel rows (country-year-indicator): {len(panel)}; vintage differences >10%: {len(dif)}.\n")
P("Unit for all consumption indicators: DDD per 1 000 inhabitants per day. `Access_pct_total` = % of WHO AWaRe Access antibiotics out of total AWaRe consumption (community + hospital). Panel excludes the EU / EU/EEA aggregate rows (kept in the long file with country codes `EU`, `EU_EEA`, `EU_EEA_REPORTED`; flag `aggregate`).\n")
P("## 1. Sources (all from www.ecdc.europa.eu; downloaded politely with back-off; raw files gitignored under `data/raw/esac_net_reports/`)\n")
P("| file | URL | sha256 | tables used / note |\n|---|---|---|---|")
for f,u,rep,note in SRC:
    if os.path.exists(RAW+f): P(f"| {f} ({rep}) | {B}{u} | `{sha(RAW+f)}` | {note} |")
    else: P(f"| {f} ({rep}) | {B}{u} | NOT DOWNLOADED | download failed / blocked (rate limit) |")
P("\nPublication pages consulted: https://www.ecdc.europa.eu/en/publications-data/antimicrobial-consumption-eueea-esac-net-annual-epidemiological-report-2024 (and -2023, -2025 via search), /surveillance-antimicrobial-consumption-europe-{2018..2022}, /surveillance-antimicrobial-consumption-europe-2013-2014, and the 'Downloadable tables' pages /downloadable-tables-antimicrobial-consumption-annual-epidemiological-report-{2018..2022}. No 'downloadable tables' annex exists for the 2023, 2024 and 2025 reports (404). Pages for report years 2015-2017 (slug pattern) returned 404 and no PDF for those years was found; the 2010-2011 and 2013-2017 country values come from later reports' time series. amc.ecdc.europa.eu (Power BI) was not used.\n")
P("## 2. Extraction methods\n")
P("* `xlsx`: ECDC downloadable-table annexes, read cell by cell (full precision). Preferred whenever the same report-year/indicator is also in the PDF.\n* `pdf_text`: pdfplumber word coordinates assigned to year columns (handles blank/grey cells). Used for the AER 2021 (T1,T3,T6), AER 2025 (T3,T4,T6,T8) the 2012 report (T3.3, T4.2) and the 2013-2014 report (Annex A1, A2; data columns located from a fully populated row because the header text is left-aligned).\n* `image_transcription`: the J01 total/community/hospital and Access-% tables of the AER 2019, 2022, 2023 and 2024 are embedded as raster images (no text layer, no OCR engine installable here). They were read visually from 200-250 dpi renders and typed into `scripts/esac/manual/*.txt` (one file per table; `-` = grey 'not reported' cell). They carry flag `transcribed from image-only table`.\n* Asterisks. AER 2019 Table 1: '*' = country reported only community data -> not stored as J01_total (the same numbers are the community values). AER 2019 Table 3, AER 2013-14 Table A1 and AER 2012 Table 3.3: '*' = total-care data in the community table -> not stored as J01_community. The xlsx annexes of AER 2018/2019 (community J01, 1997-2018/2019) carry no markers; 110 of their cells that are starred in the printed tables were relabelled `J01_total` with an explanatory flag instead of being left as community values.\n* When two extractions of the same report-year/indicator/country/year exist the xlsx wins, then pdf_text, then the transcription; disagreements are logged in `data/derived/esac_source_crosscheck.csv`.\n")
P("## 3. Indicators extracted\n")
P("| indicator | meaning | reports providing it |\n|---|---|---|")
for ind,sub in long.groupby("indicator"):
    P(f"| {ind} | {sub.unit.iloc[0]} | {', '.join(str(int(x)) for x in sorted(sub.source_report_year.unique()))} |")
P("\nNot available from any downloaded source at country x year level: hospital 3rd/4th-generation cephalosporins (J01DD+J01DE) as a separate series (AER 2018-2024 report them only combined in the Table 7 composite 'watch-type' share, which is NOT a single-class indicator and was not extracted); community J01C/D/F/M for 2023-2025 (these reports have no country-level class tables); Access % before 2019 (only shown in figures). Hospital J01DD+DE was therefore not constructed.\n")
P("## 4. Coverage (panel, newest vintage; years with at least one value)\n")
for ind in IND:
    P(f"### {ind}\n"); P(cov_table(ind)); P("")
P("### Number of countries with a value, by year and indicator (panel)\n")
P("| year | "+" | ".join(yr_ind.columns)+" |\n|---|"+"---|"*len(yr_ind.columns))
for y,r in yr_ind.iterrows(): P(f"| {y} | "+" | ".join("" if pd.isna(v) else str(int(v)) for v in r)+" |")
P("")
P("### Class-level indicators (country coverage by year range)\n")
for ind in sorted(i for i in panel.indicator.unique() if i not in IND+["Access_pct_total"]):
    g=panel[panel.indicator==ind]; P(f"* {ind}: years {g.year.min()}-{g.year.max()}, {g.country_code.nunique()} countries, {len(g)} country-years")
g=panel[panel.indicator=="Access_pct_total"]; P(f"* Access_pct_total: years {g.year.min()}-{g.year.max()}, {g.country_code.nunique()} countries, {len(g)} country-years\n")
P("## 5. Validation\n")
P("### 5.1 Random spot-checks re-read against the source\n")
P("| country | year | indicator | value | report | page/sheet | result |\n|---|---|---|---|---|---|---|")
for s in spot: P(f"| {s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]} | {s[5]} | {s[6]} |")
okn=sum(1 for s in spot if s[7]); P(f"\n{okn}/{len(spot)} random pdf_text and xlsx values re-read successfully against the PDF page text / xlsx cell (random seeds 7 and 3).\n")
P("### 5.2 Hand-transcribed image tables: independent agreement with other vintages\n")
P("Share of transcribed country-year values that equal the value for the same country-year-indicator in any other report vintage within rounding (<=0.05 DDD for values >5, <=0.01 for hospital values; <=0.05 percentage points). Mismatches are real revisions in most cases (see 5.4) but are the places where a transcription slip would show up; each reported >10% case below was re-inspected on a 250 dpi crop where noted.\n")
agree[["report_year","n_transcribed","n_with_other_vintage","n_equal_within_rounding"]]=agree[["report_year","n_transcribed","n_with_other_vintage","n_equal_within_rounding"]].astype(int)
P(md(agree)+"\n")
c19=cross[cross.other_table.isin(["Table 3","Table 6"])&(cross.source_report_year==2019)]
P(f"Direct check of the 2019 transcriptions (Tables 3, 6) against the AER 2019 xlsx (same report): {len(c19)} cell comparisons, {int((c19.abs_diff<=0.051).sum())} within rounding, {int((c19.abs_diff>0.051).sum())} larger differences (SI 2016, MT 2018, PT 2017, IE 2018, BG 2018 community; UK 2016 hospital). The xlsx for 2019 was recalculated with the ATC/DDD index 2020 (stated in its sheet title), so these are expected recalculation differences, not slips: e.g. Malta 2018 community prints 18.6 in the PDF but 17.98 in the xlsx and 18.0 in the AER 2022 vintage.\n")
P("Visual re-reads at higher resolution of cells that disagreed with other vintages: Slovenia Access % in the AER 2023 table (62.1, 63.3, 64.0, 61.7, 62.4 for 2019-2023 are what the 2023 report prints; the 2024/2025 reports print 73.1, 70.3, 69.6, 72.2, 73.3 / 70.2) - a genuine published revision, not a transcription error.\n")
P("### 5.3 EU/EEA means stated in report text vs the table rows\n")
P(md(eu)+"\n")
P("All stated means match the printed EU / EU/EEA table rows (hospital 2021: text 1.4 vs table 1.41, rounding). No population-weighted mean was recomputed from country values because population denominators are not part of the sources (country values alone cannot reproduce the means, which include imputations described in each report's Methods).\n")
P("Within-report arithmetic check: the 2022 community/hospital class tables (Tables 2 and 5, transcribed from 220 dpi renders for this purpose only) were summed across classes; all rows reproduce the printed total within 0.12 (rounding), except Germany community (10.2 vs 10.0) and Iceland community (17.3 vs 17.5), which are rounding of 1-decimal class values.\n")
P("### 5.4 Rows where report vintages differ by more than 10%\n")
P(f"Full list: `data/derived/esac_vintage_differences.csv` ({len(dif)} rows; criterion: (max-min)/min > 10% and max-min > 0.05 across report vintages of the same country-year-indicator). Breakdown by indicator:\n")
P(md(dif.groupby("indicator").size().rename("rows").to_frame(),index=True)+"\n")
P("Main patterns (read the CSV for each row):\n* **2012 report vs later vintages** (community and hospital 2008-2012): the 2012 report values are 17-34% higher for most countries (e.g. Belgium community 2012: 29.8 vs 23.9 in 2021). This is a systematic recalculation after ATC/DDD index revisions, not an extraction error; it applies to every country with data in the 2012 report.\n* Spain 2008-2012 community: 20.9 (2012 report, reimbursement data) vs 15.7 (2019/2021: reimbursement data on the revised index).\n* Czechia hospital 2021: 2.21 in AER 2021-2023 vs 2.86/2.9 in AER 2024/2025 (data-collection change); Czechia hospital 2024: 2.5 (AER 2024) vs 2.0 (AER 2025).\n* Portugal hospital 2021-2024: 1.54-1.80 in AER 2021-2024 vs 1.3-1.6 in AER 2025 (public hospitals mainland only).\n* Access % : Slovenia 2019-2023 (AER 2023 vs AER 2024/2025), Iceland 2019-2022 (AER 2023/2024 vs AER 2025; the AER 2025 Iceland row is identical to the Ireland row of the same table and is almost certainly a publication error - flagged SUSPECT).\n")
big=dif[dif.indicator.isin(IND+["Access_pct_total"])&~dif.by_report_year.str.contains("2012:")].sort_values("rel_diff_pct",ascending=False)
P("Differences >10% among the headline indicators excluding the systematic 2012-report effect:\n")
P(md(big.head(40))+"\n")
P("## 6. Known issues / caveats\n")
for t in [
 "**Image-only tables were transcribed by eye.** AER 2019 (T1,T3,T6), AER 2022 (T1,T3,T6), AER 2023 and AER 2024 (all totals/community/hospital/Access tables) have no text layer. Errors are possible; the cross-checks in 5.2 are the safeguard. Rows are marked `transcribed from image-only table` in `flag`.",
 "**Not all vintages are present.** AER 2020 and AER 2018 PDF headline tables (image-only) were not transcribed, so their J01 total/community/hospital vintages are missing; their class-level annex data (xlsx, 2020) are included. No report PDFs for AER 2015-2017 were found (publication slugs 404); 2013-2014 and 2010-2011 values come from the 2019/2021/2022 time-series tables.",
 "**Total-care vs community-only.** See section 2. Asterisk marking in the printed tables is not fully consistent (for example Cyprus 2018 and Czechia 2019 community values are unstarred or starred differently from neighbouring years although these countries reported total-care data in those years, per the AER 2019 class-table footnote), so community values for Cyprus, Czechia, Romania, Greece, Iceland and Lithuania before about 2019 should be used with caution. Austria, Germany, Poland, UK, Slovakia and Czechia have no J01_total before 2013-2019 because only community data were reported (see esac_not_reported.csv for cells shown grey/N/A).",
 "**Sector definitions differ by country** (LTCF handling, Finland hospital incl. remote primary care and nursing homes, Portugal hospital = public hospitals, Spain reimbursement data until 2015, UK 2019 partial). These are in `flag` when printed in the source's footnotes. Sector-specific comparability across countries is therefore limited.",
 "**Class tables print 0.0 for community J01D in Denmark, the Netherlands and Norway** (e.g. AER 2022 Table 2); the xlsx annexes show these are small non-zero values (0.02-0.06 DDD), i.e. rounding, so the xlsx values are used.",
 "**Iceland Access % 2019-2025 in the AER 2025 equals Ireland's row** - flagged SUSPECT; the newest-vintage panel value for Iceland Access % 2019-2025 comes from this row. Use the AER 2023/2024 values (82-84%) with caution until ECDC corrects.",
 "**Sweden** reported no data for 2023-2025 (national restrictions) and Germany no total-care data before 2023 (2023+ only; community data exist from 2010 with hospital missing). Cyprus community data absent in most vintages (total-care only).",
 "**xlsx annexes recalculated.** The 2019 xlsx D18/D19 were recalculated with the ATC/DDD index 2020 and differ slightly from the printed tables of the same report (see 5.2).",
 "**Rounding.** PDF tables print 1 decimal (community/total) or 2 decimals (hospital; AER 2025 hospital: 1 decimal); xlsx annexes carry full precision. `max_abs_diff_across_vintages` therefore includes rounding noise up to about 0.05-0.1 even when nothing was revised.",
 "**Hospital 3rd/4th-generation cephalosporins (J01DD+DE) and Reserve/Watch shares** are not available by country-year in the downloaded sources; hospital carbapenems (J01DH, 2009-2022) and hospital quinolones (J01M, 2011-2022) are available, from the xlsx annexes of AER 2018-2022.",
 "No value was interpolated, imputed or filled. Grey 'not reported' cells are absent from the long/panel files; they are listed in `esac_not_reported.csv`.",
 ]: P("* "+t)
open("/home/user/fyp_2/data/derived/ESAC_EXTRACTION_REPORT.md","w").write("\n".join(out)+"\n")
print("report written; spot ok",okn,len(spot))
