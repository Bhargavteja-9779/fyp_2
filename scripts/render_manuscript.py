#!/usr/bin/env python3
"""Render manuscript/manuscript.md -> manuscript/manuscript_rendered.md.

- {{key}} or {{key|fmt}} placeholders are filled from results/metrics.json (flattened with dots).
  fmt: Python format spec (e.g. .2f, .1f, ,d); default: value as stored. Prefix '-' in fmt (e.g. {{k|neg.1f}})
  renders the negated value (for "reduction of x%").
- [@KEY] / [@KEY1; @KEY2] citations are numbered by first appearance (Vancouver); references are built
  from manuscript/references/refs.yaml (KEY -> doi or verbatim text) via Crossref metadata and every check is
  appended to manuscript/references/verification.csv.
- Writes manuscript/rendered_values.json (all filled values) for scripts/check_numbers.py.
"""
import csv
import datetime as dt
import json
import os
import re
import time

import requests
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MS = os.path.join(ROOT, "manuscript")
CACHE = os.path.join(MS, "references", "crossref_cache.json")


def flatten(d, pre=""):
    out = {}
    for k, v in d.items():
        key = f"{pre}.{k}" if pre else str(k)
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out


def fmt_value(v, spec):
    if spec is None:
        return str(v)
    neg = spec.startswith("neg")
    if neg:
        spec, v = spec[3:], -v
    s = format(v, spec)
    return s.replace("-", "−") if isinstance(v, (int, float)) and v < 0 else s


def crossref(doi, cache):
    if doi in cache:
        return cache[doi]
    for k in range(5):
        try:
            r = requests.get(f"https://api.crossref.org/works/{doi}", timeout=60)
            if r.status_code == 200:
                cache[doi] = r.json()["message"]
                time.sleep(0.2)
                return cache[doi]
            if r.status_code == 404:
                break
        except requests.RequestException:
            pass
        time.sleep(2 * (k + 1))
    cache[doi] = None
    return None


def vancouver(m, doi):
    auth = m.get("author", [])
    names = []
    for a in auth[:6]:
        if "family" in a:
            ini = "".join(p[0] for p in re.split(r"[\s\-]+", a.get("given", "")) if p)
            names.append(f"{a['family']} {ini}".strip())
        elif "name" in a:
            names.append(a["name"])
    if len(auth) > 6:
        names.append("et al")
    title = (m.get("title") or [""])[0].rstrip(".")
    sub = (m.get("subtitle") or [""])
    if sub and sub[0]:
        title = f"{title}: {sub[0]}".rstrip(".")
    jour = (m.get("short-container-title") or m.get("container-title") or [""])[0]
    yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    vol, iss, pg = m.get("volume", ""), m.get("issue", ""), m.get("page", "") or m.get("article-number", "")
    s = f"{', '.join(names)}. {title}. {jour}. {yr}"
    if vol:
        s += f";{vol}"
        if iss:
            s += f"({iss})"
    if pg:
        s += f":{pg}"
    return s + f". doi: {doi}"


def main():
    metrics = flatten(json.load(open(os.path.join(ROOT, "results", "metrics.json"))))
    src = open(os.path.join(MS, "manuscript.md"), encoding="utf-8").read()
    used = []

    def ph(m):
        key, _, spec = m.group(1).partition("|")
        if key not in metrics:
            raise KeyError(f"placeholder {key} not in results/metrics.json")
        v = metrics[key]
        s = fmt_value(v, spec or None)
        used.append(s.replace("−", "-"))
        return s

    out = re.sub(r"\{\{([^}]+)\}\}", ph, src)
    refs = yaml.safe_load(open(os.path.join(MS, "references", "refs.yaml")))
    order = []

    def cite(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        nums = []
        for k in keys:
            if k not in refs:
                raise KeyError(f"citation {k} missing in refs.yaml")
            if k not in order:
                order.append(k)
            nums.append(order.index(k) + 1)
        nums = sorted(set(nums))
        parts, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            parts.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ",".join(map(str, nums[i:j + 1])))
            i = j + 1
        return "[" + ",".join(parts) + "]"

    out = re.sub(r"\[(@[^\]]+)\]", cite, out)
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    lines, ver = [], []
    now = dt.datetime.now(dt.UTC).isoformat()
    for i, k in enumerate(order, 1):
        r = refs[k]
        if isinstance(r, dict) and r.get("doi"):
            m = crossref(r["doi"], cache)
            if m is None:
                lines.append(f"{i}. [UNVERIFIED DOI {r['doi']}]")
                ver.append([r["doi"], "", "", "", "", "crossref", now, "not_found"])
                continue
            lines.append(f"{i}. {vancouver(m, r['doi'])}")
            ver.append([r["doi"], (m.get("title") or [""])[0][:150], ((m.get("author") or [{}])[0]).get("family", ""),
                        (m.get("issued", {}).get("date-parts") or [[""]])[0][0],
                        (m.get("container-title") or [""])[0], "crossref", now, "verified"])
        else:
            text = r["text"] if isinstance(r, dict) else str(r)
            lines.append(f"{i}. {text}")
            ver.append(["", text[:150], "", "", "", r.get("checked", "manual") if isinstance(r, dict) else "manual", now,
                        r.get("status", "needs_human_check") if isinstance(r, dict) else "needs_human_check"])
    json.dump(cache, open(CACHE, "w"))
    out = out.replace("<!--REFERENCES-->", "\n".join(lines))
    open(os.path.join(MS, "manuscript_rendered.md"), "w", encoding="utf-8").write(out)
    json.dump(sorted(set(used)), open(os.path.join(MS, "rendered_values.json"), "w"), indent=0)
    with open(os.path.join(MS, "references", "verification_manuscript.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["doi", "title", "first_author", "year", "venue", "source_checked", "checked_utc", "status"])
        w.writerows(ver)
    print(f"rendered: {len(used)} placeholders, {len(order)} references "
          f"({sum(1 for v in ver if v[-1] == 'verified')} Crossref-verified)")


if __name__ == "__main__":
    main()
