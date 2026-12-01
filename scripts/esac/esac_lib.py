"""Shared helpers for ESAC-Net report extraction."""
import re, collections
import pdfplumber

CC = {  # ECDC codes (Greece = EL)
 "Austria":"AT","Belgium":"BE","Bulgaria":"BG","Croatia":"HR","Cyprus":"CY","Czechia":"CZ","Czech Republic":"CZ",
 "Denmark":"DK","Estonia":"EE","Finland":"FI","France":"FR","Germany":"DE","Greece":"EL","Hungary":"HU",
 "Iceland":"IS","Ireland":"IE","Italy":"IT","Latvia":"LV","Liechtenstein":"LI","Lithuania":"LT","Luxembourg":"LU",
 "Malta":"MT","Netherlands":"NL","Norway":"NO","Poland":"PL","Portugal":"PT","Romania":"RO","Slovakia":"SK",
 "Slovenia":"SI","Spain":"ES","Sweden":"SE","United Kingdom":"UK","United_Kingdom":"UK",
}
AGG = {  # aggregates kept in long file only (flag 'aggregate')
 "EU/EEA":("EU_EEA","EU/EEA (report-defined mean)"),
 "EU/EEA_reported":("EU_EEA_REPORTED","EU/EEA (mean of reported data, no imputation)"),
 "EU":("EU","EU (report-defined mean)"),
}
NAMES = {v:k for k,v in CC.items() if k not in("Czech Republic","United_Kingdom")}
NUM = re.compile(r"^-?\d+(\.\d+)?[†*]?$")

def canon_country(tok):
    """tok may carry footnote letters (Czechiab, Greeceb, Finland (a)). Return key of CC/AGG or None."""
    t=re.sub(r"\s*\([a-z]\)","",tok.replace("_"," ")).strip()
    if re.match(r"(Crude|Reported) EU/EEA",t): return "EU/EEA_reported"
    if re.match(r"EU Mean",t): return "EU"
    if t=="United": return "United Kingdom"
    for k in sorted(list(CC)+list(AGG), key=len, reverse=True):
        kk=k.replace("_"," ")
        if t==kk: return k
    for k in AGG:
        kk=k.replace("_"," ")
        if t.startswith(kk) and re.fullmatch(r"[a-z\*]{1,3}",t[len(kk):]) and not kk.startswith("EU/EEA_"): return k
    # footnote letters appended
    for k in sorted(CC, key=len, reverse=True):
        kk=k.replace("_"," ")
        if t.startswith(kk) and re.fullmatch(r"[a-z\*†\d]{1,3}",t[len(kk):]): return k
    return None

def rec(country_key, year, indicator, value, unit, flag, report_year, source_file, table, page):
    if country_key in AGG:
        code,name=AGG[country_key]; flag=(flag+"; " if flag else "")+"aggregate"
    else:
        code=CC[country_key]; name=NAMES[code]
    return dict(country_code=code,country_name=name,year=int(year),indicator=indicator,value=value,unit=unit,
                flag=flag,source_report_year=int(report_year),source_file=source_file,source_table=table,source_page=(int(page) if str(page).isdigit() else page))

def parse_manual(path, source_file, flagmap=None):
    """Manual transcription files. '#meta report|table|page|indicator|unit|years'; optional '#suffix *=DROP reason' / '#suffix †=flag text'
    (a value carrying a DROP suffix is not emitted as a value; it is returned in notrep with the reason).
    '-' = not reported (grey cell). Values may carry suffix marks (*, †, ††)."""
    out=[]; notrep=[]; suf={}
    for l in open(path):
        l=l.strip()
        if not l: continue
        if l.startswith("#meta"):
            ry,tab,pg,ind,unit,years=l[6:].split("|"); years=years.split(); continue
        if l.startswith("#suffix"):
            k,v=l[8:].split("=",1); suf[k]=v; continue
        p=l.split(); name=p[0]; vals=p[1:]
        assert len(vals)==len(years),(path,name,len(vals),len(years))
        for y,v in zip(years,vals):
            if v=="-": notrep.append((name,y,ind,ry)); continue
            m=re.fullmatch(r"(-?\d+(?:\.\d+)?)([*†]*)",v); assert m,(path,name,v)
            num,sx=m.group(1),m.group(2)
            fl="transcribed from image-only table"
            if sx:
                act=suf.get(sx,"UNDEFINED SUFFIX "+sx)
                if act.startswith("DROP"): notrep.append((name,y,ind,ry,act)); continue
                fl+="; "+act
            ex=(flagmap or {}).get((name,int(y)),"")
            if ex: fl+="; "+ex
            out.append(rec(name,y,ind,float(num),unit,fl,ry,source_file,tab,pg))
    return out,notrep

def page_words(pdf_path, page_no):
    with pdfplumber.open(pdf_path) as pdf:
        return pdf.pages[page_no-1].extract_words(keep_blank_chars=False, use_text_flow=False, x_tolerance=1.5)

def rows_from_words(words, tol=3):
    rows=collections.defaultdict(list)
    for w in words:
        rows[round(w["top"]/tol)].append(w)
    # merge adjacent buckets
    keys=sorted(rows); merged=[]
    for k in keys:
        if merged and k-merged[-1][0]<=1 and False: pass
        merged.append((k,sorted(rows[k],key=lambda w:w["x0"])))
    return merged

def year_columns(words, years, group=0):
    """Locate header centres for the given years (ints); returns {year: xcenter}.
    If the header line repeats the years (side-by-side blocks) `group` picks the block (0 = leftmost)."""
    hits=[w for w in words if re.fullmatch(r"20\d\d",w["text"]) and int(w["text"]) in years]
    toprow=collections.Counter(round(w["top"]/4) for w in hits).most_common(1)[0][0]
    hits=sorted([w for w in hits if round(w["top"]/4)==toprow],key=lambda w:w["x0"])
    n=len(years); blk=hits[group*n:(group+1)*n]
    best={int(w["text"]):(w["x0"]+w["x1"])/2 for w in blk}
    assert sorted(best)==sorted(years),("header years not found",best)
    return best

def parse_year_table_text(pdf_path, page_no, years, indicator, unit, report_year, source_file, table, flag_extra="", group=0, star_drop=None, footnotes=None, cols_override=None):
    words=page_words(pdf_path,page_no)
    cols=cols_override or year_columns(words,years,group); xs=sorted(cols.values()); pitch=min(b-a for a,b in zip(xs,xs[1:]))
    hdr_top=min(w["top"] for w in words if re.fullmatch(r"(19|20)\d\d",w["text"]) and int(w["text"]) in years)
    out=[]; notrep=[]; seen=set(); dropped=[]
    cl=[]  # cluster words into text lines by vertical position (tolerance 2.5pt)
    for w in sorted([w for w in words if w["top"]>hdr_top],key=lambda w:w["top"]):
        if cl and abs(w["top"]-cl[-1][0])<=2.5: cl[-1][1].append(w)
        else: cl.append([w["top"],[w]])
    lines={i:c[1] for i,c in enumerate(cl)}
    for k in sorted(lines):
        ws=sorted(lines[k],key=lambda w:w["x0"])
        left=[w for w in ws if w["x1"]<xs[0]-pitch*0.45]
        name=" ".join(w["text"] for w in left)
        name=re.sub(r"\*+$","",name).strip()
        ck=canon_country(name) or canon_country(name.replace("EU/EEA*","EU/EEA"))
        if ck is None and name in("Crude EU/EEA**","Crude EU/EEA"): ck="EU/EEA_reported"
        if ck is None and name.startswith("EU Mean"): ck="EU"
        if ck is None and name.startswith("Reported EU/EEA"): ck="EU/EEA_reported"
        if ck is None: continue
        if ck in seen: continue
        seen.add(ck)
        got={}; mk=re.findall(r"\(([a-z])\)",name)
        for w in ws:
            t=w["text"]
            if not NUM.match(t): continue
            if t.endswith("*") and star_drop:
                xc=(w["x0"]+w["x1"])/2; yy=min(cols,key=lambda q:abs(cols[q]-xc))
                if abs(cols[yy]-xc)<=pitch*0.45: dropped.append((ck,yy,indicator,report_year,star_drop))
                continue
            xc=(w["x0"]+w["x1"])/2
            y=min(cols,key=lambda yy:abs(cols[yy]-xc))
            if abs(cols[y]-xc)>pitch*0.45: continue
            if y in got: raise ValueError(("double",ck,y))
            got[y]=t
        for y in years:
            if y in got:
                t=got[y]; fl=flag_extra
                if t.endswith("†"): fl=(fl+"; " if fl else "")+"dagger footnote (see report)"
                for m_ in mk:
                    if footnotes and m_ in footnotes: fl=(fl+"; " if fl else "")+footnotes[m_]
                out.append(rec(ck,y,indicator,float(t.rstrip("†*")),unit,fl,report_year,source_file,table,page_no))
            else: notrep.append((ck,y,indicator,report_year))
    return out,notrep+dropped


# ---------------- xlsx 'downloadable tables' annex ----------------
import openpyxl, warnings
ATC_NAMES = {"J01":"J01"}
def parse_annex_xlsx(path, report_year, source_file):
    """Parse ECDC 'downloadable tables' workbook: sheets whose title names an ATC group (J01X) and community|hospital sector.
    Returns (records, notreported list, sheet_log)."""
    warnings.simplefilter("ignore")
    wb=openpyxl.load_workbook(path,data_only=True)
    out=[]; notrep=[]; log=[]
    for ws in wb:
        title=""
        for r in ws.iter_rows(min_row=1,max_row=3):
            for c in r[:3]:
                if isinstance(c.value,str) and len(c.value)>15: title=c.value; break
            if title: break
        m=re.search(r"ATC group (J01[A-Z]*)\)",title) or re.search(r"_(J01[A-Z]*)_.*(?:community|hospital)",title)
        res=re.search(r"percentage of 'Reserve'",title)
        if not m and not res: continue
        low=title.lower()
        if "hospital" in low: sector="hospital"
        elif "community" in low: sector="community"
        else: continue
        if res: continue   # Reserve share not part of requested indicators
        ind=f"{m.group(1)}_{sector}"; unit="DDD/1000inh/day"
        hdr=None
        for r in ws.iter_rows(min_row=1,max_row=8):
            ys=[c for c in r if isinstance(c.value,(int,float)) and 1990<c.value<2030]
            if len(ys)>=5: hdr=r; break
        if hdr is None: log.append((ws.title,"no header")); continue
        years={c.column:int(c.value) for c in hdr if isinstance(c.value,(int,float)) and 1990<c.value<2030}
        # keep only the first contiguous block of year columns
        cols=sorted(years); blk=[cols[0]]
        for c in cols[1:]:
            if c==blk[-1]+1 and years[c]==years[blk[-1]]+1: blk.append(c)
            else: break
        years={c:years[c] for c in blk}
        ccol=min(years)-2   # zero-based index of the country column (column just left of first year)
        n=0; seen=set()
        for row in ws.iter_rows(min_row=hdr[0].row+1):
            nm=row[ccol].value if ccol>=0 else None
            if not isinstance(nm,str): continue
            nm0=nm.strip()
            if nm0.startswith("All country data"): break
            ck=canon_country(nm0)
            if ck is None and nm0.startswith("Crude EU/EEA"): ck="EU/EEA_reported"
            if ck is None or ck in seen: continue
            seen.add(ck)
            marker=re.findall(r"\(([a-z])\)",nm0)
            for c in row:
                if c.column in years:
                    y=years[c.column]
                    if isinstance(c.value,(int,float)):
                        fl="; ".join(f"marker ({k})" for k in marker)
                        out.append(rec(ck,y,ind,float(c.value),unit,fl,report_year,source_file,ws.title+": "+title.split(".")[0][:80],"xlsx")); n+=1
                    else: notrep.append((ck,y,ind,report_year))
        log.append((ws.title,ind,n))
    return out,notrep,log


def data_columns_from_row(pdf_path, page_no, rowname, years):
    """x-centres of the data tokens of a fully populated row (header text is left-aligned in some old reports)."""
    words=page_words(pdf_path,page_no)
    for k,r in rows_from_words(words):
        if r and r[0]["text"]==rowname:
            nums=[w for w in r if NUM.match(w["text"])]
            if len(nums)==len(years): return {y:(w["x0"]+w["x1"])/2 for y,w in zip(years,nums)}
    raise ValueError("row not usable")
