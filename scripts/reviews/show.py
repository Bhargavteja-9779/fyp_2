import json,sys
o=json.load(open("/tmp/claude-0/-home-user-fyp-2/1413ffde-e862-5234-b421-d923ddc3bba7/scratchpad/reviews/rev_comments.json"))
cap=int(sys.argv[2]); seen=set()
for x in o:
    if x['pmc'] in sys.argv[1].split(',') and (x['pmc'],x['rev'],x['dl']) not in seen:
        seen.add((x['pmc'],x['rev'],x['dl']))
        print(f"\n## {x['pmc']} | {x['journal']} {x['year']} | {x['dl']} | {x['rev']} | {x['title'][:60]}\n{x['text'][:cap]}")
