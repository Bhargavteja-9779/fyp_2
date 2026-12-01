import json,time,sys,re,os,urllib.request,urllib.parse
import xml.etree.ElementTree as ET
RAW="/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews"
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(url,tries=5):
    for i in range(tries):
        try:
            d=urllib.request.urlopen(url,timeout=90).read()
            if d.lstrip()[:1] in (b'<',b'{'): 
                if b'<html' in d[:200].lower(): raise Exception('html')
                return d
        except Exception as e: time.sleep(2+i*2)
    return b''
J='("eLife"[journal] OR "F1000Res"[journal] OR "Wellcome Open Res"[journal] OR "Gates Open Res"[journal] OR "PLoS Med"[journal] OR "PLoS One"[journal] OR "PLoS Negl Trop Dis"[journal] OR "PLoS Comput Biol"[journal] OR "BMJ Open"[journal] OR "R Soc Open Sci"[journal] OR "Nat Commun"[journal] OR "BMC Med"[journal] OR "Elife"[journal])'
Q=[
 '(antimicrobial resistance[tiab] OR antibiotic resistance[tiab]) AND (consumption[tiab] OR surveillance[tiab] OR ecological[tiab] OR "time series"[tiab] OR forecast*[tiab])',
 '(antibiotic consumption[tiab] OR antibiotic use[tiab] OR antimicrobial use[tiab] OR antibiotic prescribing[tiab]) AND resistance[tiab]',
 '(EARS-Net[tiab] OR ESAC-Net[tiab] OR "European Antimicrobial Resistance Surveillance"[tiab] OR GLASS[tiab])',
 '(antimicrobial stewardship[tiab] OR antibiotic policy[tiab]) AND ("interrupted time series"[tiab] OR "time series"[tiab])',
 '(antimicrobial resistance[tiab]) AND (burden[tiab] OR "mathematical model"[tiab] OR projection*[tiab] OR attributable[tiab])',
 '(one health[tiab]) AND (antimicrobial resistance[tiab] OR antibiotic resistance[tiab]) AND (use[tiab] OR consumption[tiab] OR country[tiab])',
 '(antibiotic resistance[tiab]) AND (countries[tiab] OR country-level[tiab] OR cross-country[tiab] OR panel[tiab]) AND (correlation[tiab] OR association[tiab])',
]
ids={}
for q in Q:
    t=urllib.parse.urlencode({'db':'pmc','term':f'({q}) AND {J}','retmax':400,'retmode':'json','sort':'date'})
    d=get(B+'esearch.fcgi?'+t); time.sleep(0.4)
    try: l=json.loads(d)['esearchresult']['idlist']
    except: l=[]
    print(len(l),q[:60]); 
    for i in l: ids[i]=1
ids=list(ids); print('total',len(ids))
json.dump(ids,open(RAW+'/ids.json','w'))
for k in range(0,len(ids),50):
    chunk=ids[k:k+50]
    fn=f"{RAW}/b{k:05d}.xml"
    if os.path.exists(fn): continue
    d=get(B+'efetch.fcgi?db=pmc&retmode=xml&id='+','.join(chunk)); time.sleep(0.5)
    open(fn,'wb').write(d)
