#!/usr/bin/env python3
"""Compare fresh calculation transcripts with the released ones.

usage: compare_replays.py CHECKOUT OUT.json
Two lines are equal when they agree after elapsed-time figures and temporary paths are masked.
"""
import difflib, hashlib, json, re, sys
from pathlib import Path
src, dest = Path(sys.argv[1]), Path(sys.argv[2])
new, old = src/"verification/replays", src/"docs/replays"
def mask(t):
    t = re.sub(r"/tmp/\S+?/verification", "<tmp>", t)
    t = re.sub(r"(?<=seconds )\d+(\.\d+)?", "#", t)
    return re.sub(r"\b\d+\.\d+(?= ?(s|sec|seconds)\b)", "#", t).splitlines()
out = {}
for p in sorted(old.glob("*.txt")):
    q = new/p.name
    if not q.is_file(): out[p.stem] = {"status": "NOT_RUN"}; continue
    a, b = mask(p.read_text()), mask(q.read_text())
    d = [l for l in difflib.unified_diff(a, b, lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
    ex = [int(x) for x in re.findall(r"^Exit (-?\d+)", q.read_text(), re.M)]
    out[p.stem] = {"status": "PASS" if ex and not any(ex) and len(ex) == len(re.findall(r"^Exit ", p.read_text(), re.M)) else "FAIL",
        "commands": len(ex), "exits": ex, "seconds": round(sum(float(x) for x in re.findall(r"^Exit -?\d+ seconds ([\d.]+)", q.read_text(), re.M)), 2),
        "sha256": hashlib.sha256(q.read_bytes()).hexdigest(), "same_output_as_release": not d, "differing_lines": d[:12]}
done = [v for v in out.values() if v["status"] != "NOT_RUN"]
summary = {"groups": len(out), "run": len(done), "passed": sum(v["status"] == "PASS" for v in done), "commands": sum(v.get("commands", 0) for v in done),
    "identical_after_masking": sum(v.get("same_output_as_release", False) for v in done)}
dest.write_text(json.dumps({"summary": summary, "groups": out}, indent=1) + "\n"); print(summary)
sys.exit(0 if summary["passed"] == len(out) else 1)
