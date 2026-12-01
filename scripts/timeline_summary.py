#!/usr/bin/env python3
"""D.3: summarise submission->acceptance from timeline_samples/*.csv into timeline_summary.csv."""
import glob
import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for p in sorted(glob.glob(os.path.join(ROOT, "journal_selection/timeline_samples/*.csv"))):
    df = pd.read_csv(p, dtype=str).fillna("")
    for subset in ("all", "amr"):
        d = df if subset == "all" else df[df.amr_topic == "1"]
        ok = d[(d.received != "") & (d.accepted != "")]
        sa = (pd.to_datetime(ok.accepted) - pd.to_datetime(ok.received)).dt.days
        sa = sa[sa >= 0]
        okp = d[(d.accepted != "") & (d.published_online != "")]
        ap = (pd.to_datetime(okp.published_online) - pd.to_datetime(okp.accepted)).dt.days
        ap = ap[ap >= 0]
        r = {"journal": os.path.basename(p)[:-4], "subset": subset, "n_sampled": len(d),
             "n_with_dates": int(len(sa)), "share_with_dates": round(len(sa) / max(len(d), 1), 3)}
        if len(sa) >= 10:
            r.update(median_days=float(np.median(sa)), q1=float(np.percentile(sa, 25)), q3=float(np.percentile(sa, 75)),
                     p10=float(np.percentile(sa, 10)), p90=float(np.percentile(sa, 90)),
                     share_le60=round(float((sa <= 60).mean()), 3), share_le90=round(float((sa <= 90).mean()), 3))
        else:
            r.update(median_days=None, note="unmeasurable (<10 articles with received+accepted dates)")
        r["median_accept_to_online"] = float(np.median(ap)) if len(ap) >= 10 else None
        rows.append(r)
out = pd.DataFrame(rows)
out.to_csv(os.path.join(ROOT, "journal_selection/timeline_summary.csv"), index=False)
print(out[out.subset == "all"].sort_values("median_days").to_string(index=False))
