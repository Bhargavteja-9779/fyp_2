#!/usr/bin/env python3
"""I.2 style linter for manuscript text (markdown or .docx).

Reports banned phrases, rationed words, em-dash density, sentence-length variance, repeated
paragraph openers, and Results/Discussion paragraphs lacking a number or citation.
Exit 1 if any banned phrase or rationing limit is violated.
Usage: python scripts/style_lint.py manuscript/manuscript.md
"""
import re
import statistics
import sys

BANNED = [r"\bdelve", r"\btapestry", r"\brealm", r"\blandscape\b", r"\bintricate", r"\bmeticulous(ly)?\b", r"\bpivotal",
          r"\bparamount", r"\bseamless(ly)?\b", r"cutting-edge", r"groundbreaking", r"revolutionary", r"unprecedented",
          r"game-changer", r"\bharness", r"\bunlock", r"shed light on", r"pave the way", r"a testament to",
          r"plays? a (crucial|vital) role", r"in today's world", r"in the era of", r"it is worth noting",
          r"it is important to note", r"silent pandemic", r"\bleverag"]
OPENER_BANNED = [r"^Notably,", r"^In conclusion,"]
RATION = {r"\bnovel\b": 2, r"not only\b.*?\bbut also\b": 1}
CHAIN = re.compile(r"^(Moreover|Furthermore|Additionally),")


def read(path):
    if path.endswith(".docx"):
        import docx
        return "\n\n".join(p.text for p in docx.Document(path).paragraphs)
    return open(path, encoding="utf-8").read()


def main(path):
    text = read(path)
    # strip markdown tables, code and references section for prose checks
    body = re.split(r"\n#+\s*References\b", text)[0]
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith(("|", "#", "!", "<"))]
    issues, warn = [], []
    low = body.lower()
    for pat in BANNED:
        for m in re.finditer(pat, low):
            issues.append(f"BANNED '{m.group(0)}' at ...{low[max(0, m.start() - 40):m.end() + 40]!r}")
    for p in paras:
        for pat in OPENER_BANNED:
            if re.match(pat, p):
                issues.append(f"BANNED opener: {p[:60]!r}")
        if p.rstrip().endswith("?"):
            issues.append(f"rhetorical question? {p[-80:]!r}")
    for pat, lim in RATION.items():
        n = len(re.findall(pat, low))
        if n > lim:
            issues.append(f"RATION '{pat}' used {n} > {lim}")
    n_robust = len(re.findall(r"\brobust", low))
    n_sig = len(re.findall(r"\bsignifican", low))
    warn.append(f"'robust' x{n_robust} (only for measured robustness); 'significant' x{n_sig} (statistical sense only)")
    words = len(re.findall(r"\w+", body))
    dashes = body.count("—")
    pages = max(words / 500, 1)
    if dashes > pages:
        issues.append(f"em dashes {dashes} > ~1 per page ({pages:.1f} pages)")
    chain = sum(1 for a, b in zip(paras, paras[1:]) if CHAIN.match(a) and CHAIN.match(b))
    if chain:
        issues.append(f"chained Moreover/Furthermore/Additionally openers: {chain}")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(paras)) if len(s.split()) > 2]
    lens = [len(s.split()) for s in sents]
    openers = {}
    for p in paras:
        w = " ".join(p.split()[:2])
        openers[w] = openers.get(w, 0) + 1
    rep = {k: v for k, v in openers.items() if v >= 3}
    if rep:
        warn.append(f"repeated paragraph openers: {rep}")
    sec = None
    for line in body.split("\n\n"):
        s = line.strip()
        if s.startswith("#"):
            sec = s.lower()
            continue
        if sec and ("results" in sec or "discussion" in sec) and s and not s.startswith(("|", "!", "<")):
            if not re.search(r"\d|\[\d|\(\w+ et al|\{\{", s):
                warn.append(f"no number/citation in {sec.strip('# ')} paragraph: {s[:70]!r}")
    print(f"words={words} paragraphs={len(paras)} sentences={len(sents)} "
          f"sent_len mean={statistics.mean(lens) if lens else 0:.1f} sd={statistics.pstdev(lens) if lens else 0:.1f}")
    for w in warn:
        print("WARN", w)
    for i in issues:
        print("FAIL", i)
    print(f"style_lint: {len(issues)} failures, {len(warn)} warnings")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
