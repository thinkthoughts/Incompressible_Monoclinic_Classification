#!/usr/bin/env python3
"""Independent integrity and cost facts for the pinned checkout.

usage: integrity.py CHECKOUT EXTRACTED OUT.json
"""
import csv, gzip, hashlib, io, json, re, subprocess, sys, zipfile
from pathlib import Path, PurePosixPath
sys.setrecursionlimit(100000)
src, ext, dest = map(Path, sys.argv[1:4])
sha = lambda b: hashlib.sha256(b).hexdigest()
git = lambda *a: subprocess.run(["git", "-C", str(src), *a], capture_output=True, text=True, check=True).stdout
man = {l[66:]: l[:64] for l in (src/"SHA256SUMS").read_text().splitlines()}
tracked = set(git("ls-tree", "-r", "--name-only", "HEAD").split("\n")) - {""}
blobs = {n: subprocess.run(["git", "-C", str(src), "show", "HEAD:" + n], capture_output=True, check=True).stdout for n in tracked}
o = {"commit": git("rev-parse", "HEAD").strip(), "tree": git("rev-parse", "HEAD^{tree}").strip(), "tracked_files": len(tracked),
  "manifest_entries": len(man), "tracked_not_in_manifest": sorted(tracked - set(man)), "manifest_not_tracked": sorted(set(man) - tracked),
  "manifest_digest_failures": sorted(n for n in man if n in blobs and sha(blobs[n]) != man[n])}
ad = {l[66:]: l[:64] for l in (src/"lean/ASSETS.sha256").read_text().splitlines()}
inputs = {l[66:]: l[:64] for l in (src/"lean/Inputs.sha256").read_text().splitlines()}
want = {"Monoclinic-Lean-056.zip": set(inputs), "Monoclinic-Prints-056.zip": {f"transcripts/{i:03}.{e}" for i in range(1, 316) for e in ("zst", "json")},
  "Monoclinic-Kernel-056.zip": {"kernel/" + n for n in ("Scope.md", "closure.tsv.zst", "exit.json", "kernel.json", "runtime-names.tsv")}}
o["archives"] = {}
for n, w in want.items():
    p = src/"assets"/n
    with zipfile.ZipFile(p) as z:
        names = z.namelist(); bad = z.testzip()
        o["archives"][n] = {"sha256": sha(p.read_bytes()), "matches_ASSETS": sha(p.read_bytes()) == ad[n], "bytes": p.stat().st_size, "members": len(names), "duplicates": len(names) - len(set(names)),
            "missing": sorted(w - set(names)), "unexpected": sorted(set(names) - w), "unsafe_paths": [x for x in names if x.startswith("/") or ".." in PurePosixPath(x).parts or "\\" in x],
            "crc_failure": bad, "uncompressed_bytes": sum(i.file_size for i in z.infolist())}
        if "Lean" in n: o["source_inventory_digest_failures"] = [x for x in names if sha(z.read(x)) != inputs.get(x)]
pins = {}
for p in ("Leaves", "Twist", "Contact", "Mechanics"):
    m = json.loads((ext/"lean"/p/"lake-manifest.json").read_text())
    pins[p] = {"toolchain": (ext/"lean"/p/"lean-toolchain").read_text().strip(), "siblings": [q["name"] for q in m["packages"] if q["type"] == "path"], "git": {q["name"]: q["rev"] for q in m["packages"] if q["type"] == "git"}}
o["pins"] = pins; o["pins_agree"] = len({json.dumps([v["toolchain"], v["git"]], sort_keys=True) for v in pins.values()}) == 1
tsv = lambda p: list(csv.DictReader(io.StringIO(gzip.decompress(p.read_bytes()).decode()), delimiter="\t"))
g = json.loads(gzip.decompress((src/"lean/evidence/graph.json.gz").read_bytes()))["imports"]
sec = {r["module"]: float(r["seconds"]) for r in tsv(src/"lean/evidence/build.tsv.gz") if r["exit"] == "0"}
memo, deep = {}, {}
def cp(n):
    if n not in memo:
        memo[n] = sec.get(n, 0) + max((cp(x) for x in g[n]), default=0); deep[n] = 1 + max((deep[x] for x in g[n]), default=0)
    return memo[n]
def cone(r):
    s, q = set(), [r]
    while q:
        n = q.pop()
        if n not in s: s.add(n); q += g[n]
    return s
o["schedule"] = {"critical_path_hours_all": round(max(map(cp, g)) / 3600, 2), "critical_path_hours_terminal": round(cp("MCJoin.Stage056") / 3600, 2), "longest_import_chain": max(deep.values()),
  "note": "Recorded per-module seconds along the longest import chain. This bounds wall time from below on the audited machine, for any number of cores."}
b = src/"build/lean056"
if b.is_dir():
    olean = [p for q in ("Leaves", "Twist", "Contact", "Mechanics") for p in (b/q/".lake/build").rglob("*") if p.is_file()] 
    o["probe_disk"] = {"olean_bytes": sum(p.stat().st_size for p in olean if p.suffix == ".olean"), "all_build_bytes": sum(p.stat().st_size for p in olean), "oleans": sum(p.suffix == ".olean" for p in olean)}
o["pass"] = not (o["tracked_not_in_manifest"] != ["SHA256SUMS"] or o["manifest_not_tracked"] or o["manifest_digest_failures"] or o["source_inventory_digest_failures"] or not o["pins_agree"]
  or any(not a["matches_ASSETS"] or a["missing"] or a["unexpected"] or a["unsafe_paths"] or a["crc_failure"] or a["duplicates"] for a in o["archives"].values()))
dest.write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps({k: o[k] for k in o if k != "pins"}, indent=0)); sys.exit(0 if o["pass"] else 1)
