#!/usr/bin/env python3
"""I.3 number integrity.

1. Every {{placeholder}} in manuscript/manuscript.md must resolve to a key in results/metrics.json.
2. Every number in the rendered manuscript (manuscript/Final_Manuscript.docx or a given file) must be
   (a) a value produced by a placeholder, (b) in the allow-list of non-result numbers
   (manuscript/number_allowlist.txt: years, pre-registered settings, guideline numbers, etc.), or
   (c) inside the reference list. Unmatched numbers are printed; exit 1 if any.
   Tables are produced by scripts/make_tables.py directly from results/metrics.json and are appended after
   the reference split, so their provenance is guaranteed by construction rather than checked here.
Usage: python scripts/check_numbers.py [rendered.docx|rendered.md]
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = re.compile(r"(?<![\w.])[-−]?\d+(?:[.,]\d+)*(?:\.\d+)?%?")


def flatten(d, pre=""):
    out = {}
    for k, v in d.items():
        key = f"{pre}.{k}" if pre else str(k)
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out


def norm(s):
    return s.replace("−", "-").replace(",", "").rstrip("%").lstrip("+")


def main():
    metrics = flatten(json.load(open(os.path.join(ROOT, "results", "metrics.json"))))
    src = open(os.path.join(ROOT, "manuscript", "manuscript.md"), encoding="utf-8").read()
    missing = sorted({m for m in re.findall(r"\{\{([^}]+)\}\}", src) if m.split("|")[0] not in metrics})
    for m in missing:
        print("UNRESOLVED placeholder", m)
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "manuscript", "Final_Manuscript.docx")
    if target.endswith(".docx"):
        import docx
        doc = docx.Document(target)
        parts = [p.text for p in doc.paragraphs]
        for t in doc.tables:
            for row in t.rows:
                parts += [c.text for c in row.cells]
        text = "\n".join(parts)
    else:
        text = open(target, encoding="utf-8").read()
    text = re.split(r"\n\s*(?:#+\s*)?References\s*\n", text)[0]
    text = re.sub(r"\[[\d,–\s]+\]", " ", text)  # citation numbers
    text = text.replace("CC BY 4.0", "CC BY").replace("100 000", "100000").replace("1 000", "1000")
    allowed = set()
    rendered_vals = json.load(open(os.path.join(ROOT, "manuscript", "rendered_values.json")))
    allowed |= {norm(str(v)) for v in rendered_vals}
    al = os.path.join(ROOT, "manuscript", "number_allowlist.txt")
    if os.path.exists(al):
        allowed |= {norm(x.strip()) for x in open(al) if x.strip() and not x.startswith("#")}
    bad = []
    for m in NUM.finditer(text):
        v = norm(m.group(0))
        if v in allowed or v.lstrip("-") in allowed:
            continue
        bad.append((m.group(0), text[max(0, m.start() - 50):m.end() + 30].replace("\n", " ")))
    for v, ctx in bad:
        print(f"UNMATCHED {v!r}: ...{ctx}...")
    print(f"check_numbers: {len(missing)} unresolved placeholders, {len(bad)} unmatched numbers")
    return 1 if (missing or bad) else 0


if __name__ == "__main__":
    sys.exit(main())
