#!/usr/bin/env python3
"""Query a freshly built import cone and compare it with the archived transcripts.

usage: fresh_cone.py CHECKOUT EXTRACTED ROOT_MODULE OUT.json
Needs ROOT_MODULE already built with `lake build` in CHECKOUT/build/lean056/Mechanics.
For every public declaration in the cone it reruns #check, #print and, for theorems, #print axioms,
and compares the exact text with the archive. Only the named cone is covered.
"""
import collections, csv, gzip, hashlib, io, json, re, subprocess, sys, time
from pathlib import Path
import zstandard
src, ext, root, dest = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
mech = src/"build/lean056/Mechanics"
tsv = lambda p: list(csv.DictReader(io.StringIO(gzip.decompress(p.read_bytes()).decode()), delimiter="\t"))
files = {".".join(p.relative_to(ext/"lean").with_suffix("").parts[1:]): p for p in (ext/"lean").rglob("*.lean")}
cone, q = set(), [root]
while q:
    m = q.pop()
    if m in cone: continue
    cone.add(m); q += [x for l in re.findall(r"^import +(.+)$", files[m].read_text(), re.M) for x in l.split() if x in files]
rel = {files[m].relative_to(ext/"lean").as_posix() for m in cone}
led = [r for r in tsv(src/"lean/declarations.tsv.gz") if r["file"] in rel]
rec = {r["name"]: r for r in tsv(src/"lean/evidence/ordered.tsv.gz")}
unpacked = all(hashlib.sha256((src/"build/lean056"/f).read_bytes()).digest() == hashlib.sha256((ext/"lean"/f).read_bytes()).digest() for f in rel)
cmd = f"import {root}\nimport Lean\n" + "".join(f"#check {r['name']}\n#print {r['name']}\n" + (f"#print axioms {r['name']}\n" if r["kind"] == "theorem" else "") for r in led)
t = time.monotonic()
p = subprocess.run(["lake", "env", "lean", "--json", "-j1", "-s", "131072", "--stdin"], cwd=mech, input=cmd.encode(), capture_output=True)
sec = round(time.monotonic() - t, 1)
msgs = [json.loads(l) for l in p.stdout.decode().splitlines() if l.startswith("{")]
line = 3; want = []
for r in led:
    want.append((line, r, "type")); want.append((line + 1, r, "print")); line += 2
    if r["kind"] == "theorem": want.append((line, r, "axioms")); line += 1
by = collections.defaultdict(list)
for m in msgs: by[m["pos"]["line"]].append(m)
res = collections.Counter(); diffs = []; axioms = collections.Counter()
for ln, r, k in want:
    ms = by.get(ln, [])
    if len(ms) != 1 or ms[0]["severity"] != "information": res[k + " missing"] += 1; diffs.append([r["name"], k, [m["data"][:200] for m in ms]]); continue
    text = ms[0]["data"]
    if k == "axioms":
        g = re.search(r"\[([^\]]*)\]", text); got = " ".join(sorted(x.strip() for x in g[1].split(","))) if g else "none"
        same = got == rec[r["name"]]["logical_dependencies"]; axioms[got] += 1
    else:
        same = hashlib.sha256((text.rstrip("\n") + "\n").encode()).hexdigest() == rec[r["name"]][k + "_sha256"]
    res[k + (" same" if same else " different")] += 1
    if not same: diffs.append([r["name"], k, text[:300]])
out = {"root": root, "modules": len(cone), "sources_equal_archive": unpacked, "public_declarations": len(led), "public_theorems": sum(r["kind"] == "theorem" for r in led),
    "lean_exit": p.returncode, "query_seconds": sec, "comparison": dict(res), "axiom_sets": dict(axioms), "differences": diffs[:40],
    "fortyfour_type": next((by[l][0]["data"] for l, r, k in want if r["name"] == "Mono.Join.fortyfour" and k == "type" and by.get(l)), None)}
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n"); print({k: v for k, v in out.items() if k != "differences"})
sys.exit(0 if p.returncode == 0 and unpacked and not diffs else 1)
