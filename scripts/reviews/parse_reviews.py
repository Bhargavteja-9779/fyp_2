import glob,re,json,sys
import xml.etree.ElementTree as ET
RAW="/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews"
TYPES={'reviewer-report','referee-report','decision-letter','aggregated-review-documents','editor-report','author-comment','reviewer-comment'}
out=[]
def txt(e): return re.sub(r'\s+',' ',''.join(e.itertext())).strip()
for fn in sorted(glob.glob(RAW+'/b*.xml')):
    try: root=ET.parse(fn).getroot()
    except Exception as e:
        print('bad',fn,e); continue
    for art in root.findall('article'):
        def idv(t):
            e=art.find(f".//article-meta/article-id[@pub-id-type='{t}']"); return e.text if e is not None else ''
        pmc=idv('pmcid') or idv('pmc') ; doi=idv('doi')
        title=txt(art.find('.//article-meta/title-group/article-title')) if art.find('.//article-meta/title-group/article-title') is not None else ''
        j=art.find('.//journal-meta//journal-title'); j=txt(j) if j is not None else ''
        y=art.find('.//article-meta/pub-date/year'); y=y.text if y is not None else ''
        for sa in art.findall('sub-article'):
            t=sa.get('article-type','')
            if t not in ('reviewer-report','referee-report','decision-letter','aggregated-review-documents','editor-report'): continue
            lab=txt(sa.find('.//title-group/article-title')) if sa.find('.//title-group/article-title') is not None else ''
            body=sa.find('body'); b=txt(body) if body is not None else txt(sa)
            out.append(dict(pmc=pmc,doi=doi,title=title,journal=j,year=y,type=t,label=lab,text=b))
json.dump(out,open(RAW+'/reports.json','w'))
from collections import Counter
c=Counter((o['pmc'],o['title'][:80],o['journal']) for o in out)
print(len(out),len(c))
for k,v in c.items(): print(v,k)
