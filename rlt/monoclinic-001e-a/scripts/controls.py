#!/usr/bin/env python3
"""Mutation controls for the public Stage 056 evidence checker (lean/check.py).

usage: controls.py CHECKOUT WORKDIR OUT.json
Every case edits a hard-linked scratch copy and never the checkout. DETECT cases must be refused.
BOUNDARY cases must be accepted: each one documents something the public checker leaves to
another check (the repository manifest, or a fresh Lean run).
"""
import csv, gzip, hashlib, io, json, os, shutil, subprocess, sys, zipfile
from pathlib import Path
import zstandard
src, work, dest = map(Path, sys.argv[1:4])
work.mkdir(parents=True, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
def put(p, b):
    p.unlink(); p.write_bytes(b)            # break the hard link first
def gz(p, f):
    put(p, gzip.compress(f(gzip.decompress(p.read_bytes()).decode()).encode(), mtime=0))
def once(t, a, b):
    assert t.count(a) >= 1, a
    return t.replace(a, b, 1)
def rezip(p, edit):
    t = p.with_suffix(".new")
    with zipfile.ZipFile(p) as a, zipfile.ZipFile(t, "w", zipfile.ZIP_STORED) as b:
        for i in a.infolist():
            data = edit(i.filename, a.read(i))
            if data is not None: b.writestr(i.filename, data)
    t.replace(p)
def asset_digest(r, name):
    s = r/"lean/ASSETS.sha256"
    put(s, "".join((sha((r/"assets"/name).read_bytes()) + l[64:] if l.rstrip().endswith(name) else l) for l in s.read_text().splitlines(True)).encode())
IDX, SRC, EVI = [], ["--source"], ["--evidence"]
def flip(r):
    p = r/"assets/Monoclinic-Lean-056.zip"; b = bytearray(p.read_bytes()); b[len(b)//2] ^= 1; put(p, bytes(b))
def edit_source(r):
    rezip(r/"assets/Monoclinic-Lean-056.zip", lambda n, b: b.replace(b"(iso : SmoothIsotropic) (nr", b"(iso : True) (nr") if n.endswith("RavelClassification.lean") else b)
    asset_digest(r, "Monoclinic-Lean-056.zip")
def drop_source(r):
    rezip(r/"assets/Monoclinic-Lean-056.zip", lambda n, b: None if n.endswith("MCJoin/FortyFour.lean") else b)
    asset_digest(r, "Monoclinic-Lean-056.zip")
def sorry_index(r):
    gz(r/"lean/declarations.tsv.gz", lambda t: "".join(l.replace("Classical.choice Quot.sound propext", "Classical.choice Quot.sound propext sorryAx") if l.startswith("Mono.Join.fortyfour\t") else l for l in t.splitlines(True)))
def drop_index(r):
    gz(r/"lean/declarations.tsv.gz", lambda t: "".join(l for l in t.splitlines(True) if not l.startswith("Mono.Join.fortyfour\t")))
def fail_receipt(r):
    def f(t):
        ls = t.splitlines(True); v = ls[1].split("\t"); v[6] = "1"; ls[1] = "\t".join(v); return "".join(ls)
    gz(r/"lean/evidence/build.tsv.gz", f)
def sorry_transcript(r):
    # the axiom report itself is changed; archive digest and per-part receipt are refreshed to match
    D = zstandard.ZstdDecompressor(); C = zstandard.ZstdCompressor(); new = {}
    def f(n, b):
        if n == "transcripts/006.zst":
            t = D.decompress(b, max_output_size=1 << 30).decode()
            t2 = once(t, "'Mono.Join.fortyfour' depends on axioms: [propext, Classical.choice, Quot.sound]", "'Mono.Join.fortyfour' depends on axioms: [propext, Classical.choice, sorryAx]").encode()
            new.update(raw=t2, z=C.compress(t2)); return new["z"]
        return b
    p = r/"assets/Monoclinic-Prints-056.zip"; rezip(p, f)
    def g(n, b):
        if n == "transcripts/006.json":
            m = json.loads(b); m.update(compressed_sha256=sha(new["z"]), sha256=sha(new["raw"]), size=len(new["raw"])); return json.dumps(m).encode()
        return b
    rezip(p, g); asset_digest(r, "Monoclinic-Prints-056.zip")
def object_digest(r):
    def f(t):
        ls = t.splitlines(True); v = ls[1].split("\t"); v[4] = "0.01"; v[7] = "0"*64; ls[1] = "\t".join(v); return "".join(ls)
    gz(r/"lean/evidence/build.tsv.gz", f)
def reachable(r):
    D = zstandard.ZstdDecompressor(); C = zstandard.ZstdCompressor(level=3)
    p = r/"assets/Monoclinic-Kernel-056.zip"; z = zipfile.ZipFile(p)
    raw = D.stream_reader(z.read("kernel/closure.tsv.zst")).read()
    raw = raw.replace(b"\nreachable\t247072\n", b"\nreachable\t247000\n"); h = sha(raw); z.close()
    k = json.loads((r/"lean/evidence/kernel.json").read_text()); k["totals"]["reachable"] = 247000; k["sha256"] = h; k["receipt"]["sha256"] = h
    kb = json.dumps(k).encode()
    def f(n, b):
        return {"kernel/closure.tsv.zst": C.compress(raw), "kernel/kernel.json": kb, "kernel/exit.json": json.dumps(k["receipt"]).encode()}.get(n, b) if not n.endswith("closure.tsv.zst") else C.compress(raw)
    rezip(p, f); put(r/"lean/evidence/kernel.json", kb); asset_digest(r, "Monoclinic-Kernel-056.zip")
CASES = [
 ("D1", "DETECT", "one bit flipped in the Lean archive", flip, SRC),
 ("D2", "DETECT", "isotropic premise replaced by True in one theorem, archive digest refreshed", edit_source, SRC),
 ("D3", "DETECT", "one Lean file missing, archive digest refreshed", drop_source, SRC),
 ("D4", "DETECT", "sorryAx added to one index row", sorry_index, IDX),
 ("D5", "DETECT", "one theorem removed from the index", drop_index, IDX),
 ("D6", "DETECT", "one build receipt changed to a failure", fail_receipt, IDX),
 ("D7", "DETECT", "sorryAx in one axiom report, digests and part receipt refreshed", sorry_transcript, EVI),
 ("B1", "BOUNDARY", "object digest and build time replaced in one build receipt", object_digest, IDX),
 ("B2", "BOUNDARY", "reachable total changed consistently in traversal and receipt", reachable, EVI),
]
res = []
for cid, kind, what, edit, flags in CASES:
    r = work/cid
    if r.exists(): shutil.rmtree(r)
    r.mkdir()
    for d in ("lean", "assets", "docs/registers"): shutil.copytree(src/d, r/d, copy_function=os.link)
    os.link(src/"paper-lean-map.tsv", r/"paper-lean-map.tsv"); os.link(src/"SHA256SUMS", r/"SHA256SUMS")
    edit(r)
    p = subprocess.run([sys.executable, "lean/check.py", *flags], cwd=r, capture_output=True, text=True)
    want = "refused" if kind == "DETECT" else "accepted"
    got = "accepted" if p.returncode == 0 else "refused"
    # the repository manifest must see every mutation, including the BOUNDARY ones
    bad = [l[66:] for l in (r/"SHA256SUMS").read_text().splitlines() if (r/l[66:]).is_file() and sha((r/l[66:]).read_bytes()) != l[:64]]
    last = (p.stderr.strip().splitlines() or p.stdout.strip().splitlines() or [""])[-1]
    res.append({"id": cid, "kind": kind, "mutation": what, "mode": flags or ["index"], "expected": want, "observed": got, "exit": p.returncode,
        "message": last[:200], "files_flagged_by_repository_manifest": bad, "as_expected": want == got and bool(bad)})
    print(cid, kind, got, "| manifest flags", len(bad), "|", what, "|", last[:90]); shutil.rmtree(r)
# the untouched checkout must still pass after all controls
p = subprocess.run([sys.executable, "lean/check.py", "--source"], cwd=src, capture_output=True, text=True)
res.append({"id": "P0", "kind": "POSITIVE", "mutation": "none", "mode": SRC, "expected": "accepted", "observed": "accepted" if p.returncode == 0 else "refused", "exit": p.returncode, "as_expected": p.returncode == 0})
print("P0 POSITIVE", res[-1]["observed"])
ok = all(c["as_expected"] for c in res)
dest.write_text(json.dumps({"checker": "lean/check.py at the pinned commit", "cases": res, "all_as_expected": ok}, indent=1) + "\n")
sys.exit(0 if ok else 1)
