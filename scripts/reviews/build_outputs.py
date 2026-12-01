import json,csv,re
RAW="/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews"
o=json.load(open(RAW+'/rev_comments.json'))
sel="PMC10939247 PMC10843100 PMC12585039 PMC8248656 PMC10241372 PMC12321080 PMC13094956 PMC8560094 PMC8947615 PMC10270628 PMC10890735 PMC8439449 PMC9473402 PMC13792680 PMC12445463 PMC11870371 PMC10124824 PMC10079031 PMC8382177 PMC12858072".split()
papers={};seen=set()
for x in o:
    if x['pmc'] not in sel: continue
    k=(x['pmc'],x['rev'],x['dl'])
    if k in seen: continue
    seen.add(k); papers.setdefault(x['pmc'],dict(x,reps=[]))['reps'].append(f"{x['rev']} [{x['dl']}]")
rows=[]
for p in sel:
    d=papers.get(p)
    if not d: continue
    rows.append(d)
with open('/home/user/fyp_2/REVIEW/real_reviews_sources.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['paper','journal','year','pmcid','doi','n_reports','link'])
    for d in rows:
        w.writerow([d['title'],d['journal'],d['year'],d['pmc'],d['doi'],len(d['reps']),f"https://www.ncbi.nlm.nih.gov/pmc/articles/{d['pmc']}/"])
tot=sum(len(d['reps']) for d in rows); print(len(rows),tot)
md=["| # | Paper (journal, year) | PMCID / DOI | Reports (label) |","|---|---|---|---|"]
for i,d in enumerate(rows,1):
    t=d['title'].replace('|','/')[:110]
    md.append(f"| {i} | {t} ({d['journal']}, {d['year']}) | [{d['pmc']}](https://www.ncbi.nlm.nih.gov/pmc/articles/{d['pmc']}/) / {d['doi']} | {len(d['reps'])}: {'; '.join(d['reps'])} |")
open(RAW+'/table.md','w').write('\n'.join(md))
