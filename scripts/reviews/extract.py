import json,re
from collections import defaultdict
RAW="/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews"
R=json.load(open(RAW+'/reports.json'))
out=[]
for r in R:
    t=r['text']
    parts=re.split(r'(Reviewer\s*#?\s*\d+\s*[:.]?)',t)
    # parts: pre, label, body, label, body...
    for i in range(1,len(parts)-1,2):
        lab=re.sub(r'\s+',' ',parts[i]).strip(' :.'); body=parts[i+1]
        body=re.split(r'\*{5,}|6\. Review Comments to the Author|PLOS authors have|Please note while forming',body)[0].strip()
        if len(body)<250: continue
        if re.match(r'\s*(Yes|No|Partly)\b',body) and len(body)<400: continue
        out.append(dict(pmc=r['pmc'],doi=r['doi'],title=r['title'],journal=r['journal'],year=r['year'],dl=r['label'],rev=lab,text=body))
json.dump(out,open(RAW+'/rev_comments.json','w'))
c=defaultdict(int)
for o in out: c[o['pmc']]+=1
print(len(out),len(c))
