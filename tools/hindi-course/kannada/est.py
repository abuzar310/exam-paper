"""Check a Kannada line file: python3 est.py text/<n>.json
Estimated spoken time = 1/14.5 s per character (digits left out) + 0.6 s per number; must be <= limit_s (lines marked approved_keep are not checked).
Also: no Latin letters, no empty line, and every number on the English caption should be said."""
import json, re, sys
d = json.load(open(sys.argv[1])); bad = 0; tot = 0
for r in d["lines"]:
    if r.get("approved_keep"): continue
    kn = r.get("kn", "").strip()
    nums = re.findall(r"\d+", kn)
    est = len(re.sub(r"\d", "", kn)) / 14.5 + 0.6 * len(nums)
    tot += len(kn)
    msg = []
    if not kn: msg.append("EMPTY")
    if est > r["limit_s"]: msg.append(f"TOO LONG: est {est:.1f}s > {r['limit_s']:.1f}s, cut about {int((est - r['limit_s']) * 14.5) + 1} chars")
    if re.search(r"[A-Za-z]", kn): msg.append("LATIN LETTERS: " + ",".join(re.findall(r"[A-Za-z]+", kn)))
    if re.search(r"ma'?am|ಮೇಡಂ|ಮ್ಯಾಮ್|ಟೀಚರ್|ಸ್ಯಾಂಪಲ್", kn, re.I): msg.append("NAMING RULE")
    cap = set(re.findall(r"\d+", r["caption"].replace(",", ""))); said = set(re.findall(r"\d+", kn.replace(",", "")))
    miss = sorted(cap - said - set(x for x in cap if any(x in s for s in said)))
    if miss: msg.append(f"caption numbers not heard: {miss}")
    if msg: bad += 1; print(r["id"], f"({est:.1f}/{r['limit_s']}s)", " | ".join(msg))
print(f"{len(d['lines'])} lines, {tot} Kannada characters, {bad} with notes")
