import json,re,sys
R=json.load(open("/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews/reports.json"))
sel=sys.argv[1].split(',')
kw=re.compile(r'confound|bias|causal|causation|limitation|validat|overfit|denominator|ecolog|lag|sensitivity|assumption|generali|reproduc|code|availab|uncertain|autocorrel|stationar|multiple|power|sample|represent|interpret|overstat|claim|policy|forecast|projection|calibrat|missing|surveillance|heterogen|temporal|correlat|association|counterfactual|control|baseline|seasonal|COVID|duplicate|undercount|ascertain',re.I)
for r in R:
    if r['pmc'] in sel:
        ss=re.split(r'(?<=[.?!])\s+',r['text']); keep=[s for s in ss if kw.search(s) and 60<len(s)<500]
        t=' '.join(keep)[:int(sys.argv[2])]
        print(f"\n### {r['pmc']} | {r['journal']} | {r['year']} | {r['type']} | {r['label'][:60]} | {r['title'][:70]}\n{t}")
