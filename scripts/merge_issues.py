#!/usr/bin/env python3
"""J.2: merge REVIEW/issues_R*.csv into REVIEW/issues.csv (union by id; keeps status/fix_commit/evidence_file
of existing rows). Columns: id,round,severity,summary,status,fix_commit,evidence_file,location,exact_fix."""
import glob, os
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "REVIEW", "issues.csv")
cols = ["id", "round", "severity", "summary", "status", "fix_commit", "evidence_file", "location", "exact_fix"]
old = pd.read_csv(P, dtype=str) if os.path.exists(P) else pd.DataFrame(columns=cols)
new = []
for f in sorted(glob.glob(os.path.join(ROOT, "REVIEW", "issues_R*.csv"))):
    d = pd.read_csv(f, dtype=str).fillna("")
    for _, r in d.iterrows():
        new.append({"id": r["id"], "round": r.get("round", ""), "severity": r["severity"].strip().upper(),
                    "summary": r["summary"], "status": "open", "fix_commit": "", "evidence_file": "",
                    "location": r.get("location", ""), "exact_fix": r.get("exact_fix", "")})
new = pd.DataFrame(new, columns=cols)
m = pd.concat([old, new[~new["id"].isin(old["id"])]], ignore_index=True)
m.to_csv(P, index=False)
o = m[m.status == "open"]
print(f"issues: {len(m)} total, open by severity: {o.severity.value_counts().to_dict()}")
