#!/usr/bin/env python3
"""Acceptance of the sealed RLT-MONOCLINIC-001E-A candidate. Standard library only.

  python accept.py                    check the seal, receipts and every figure used by the verdicts
  python accept.py --fresh EVIDENCE   also compare with an independent replay made by replay.sh
  python accept.py --selftest         show that damaged candidates are refused

Exit 0 means the checks named above passed. It means neither peer review nor a full Lean replay.
"""
import hashlib, json, re, shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads(p.read_text())
def dig(o, path):
    for k in path.split("/"): o = o[int(k)] if isinstance(o, list) else o[k]
    return o
def seal(D):
    bad = []; m = {}
    for l in (D/"MANIFEST.sha256").read_text().splitlines():
        if not re.fullmatch(r"[0-9a-f]{64}  \S.*", l) or l[66:] in m: bad.append("manifest line " + l[:80]); continue
        m[l[66:]] = l[:64]
    have = {p.relative_to(D).as_posix() for p in D.rglob("*") if p.is_file() and "__pycache__" not in p.parts} - {"MANIFEST.sha256"}
    bad += ["missing " + n for n in sorted(set(m) - have)] + ["unlisted " + n for n in sorted(have - set(m))]
    return bad + ["changed " + n for n in sorted(set(m) & have) if sha(D/n) != m[n]]
def receipts(D):
    bad = []
    for p in sorted((D/"evidence/runs").glob("*.json")):
        r = load(p); f = D/"evidence"/r["log"]
        if not f.is_file() or sha(f) != r["log_sha256"]: bad.append(p.name + ": log differs from its receipt")
        if r["uid"] == 0: bad.append(p.name + ": ran as root")
    return bad
def figures(D):
    R = load(D/"RESULTS.json"); bad = []
    ids = [o["id"] for o in R["obligations"]]
    if ids != [f"E-A{i:02}" for i in range(1, 10)]: bad.append("obligation list " + str(ids))
    for o in R["obligations"]:
        if o["verdict"] not in R["verdict_vocabulary"]: bad.append(o["id"] + " verdict " + o["verdict"])
        for run, want in o.get("runs", {}).items():
            r = load(D/"evidence/runs"/(run + ".json"))
            if r["exit"] != want or r["timed_out"]: bad.append(f"{o['id']} {run}: exit {r['exit']}, stated {want}")
        for e in o.get("evidence", []):
            got = dig(load(D/"evidence"/e["file"]), e["at"])
            if got != e["value"]: bad.append(f"{o['id']} {e['file']}:{e['at']} is {got!r}, stated {e['value']!r}")
    return bad
VOLATILE = {"integrity.json": ["probe_disk"], "fresh_cone.json": ["query_seconds"]}
def fresh(D, E):
    bad, seen = [], []
    for n in ("integrity", "accounting", "hypotheses", "interface", "controls", "replays", "fresh_cone", "objects"):
        a, b = D/"evidence"/(n + ".json"), E/(n + ".json")
        if not b.is_file(): print("  NOT_RUN in the replay:", n); continue
        x, y = load(a), load(b)
        for k in VOLATILE.get(a.name, []): x.pop(k, None); y.pop(k, None)
        if n == "replays":
            for z in (x, y):
                for g in z["groups"].values(): g.pop("seconds", None); g.pop("sha256", None)
        seen.append(n)
        if x != y: bad.append(n + ".json differs from the candidate")
    pr = E/"probe"
    if pr.is_dir():
        seen.append("probe")
        for p in sorted((D/"evidence/probe").glob("*.nanoda.jsonl")):
            v = lambda q: sorted((d["name"], d["verdict"]) for d in map(json.loads, q.read_text().splitlines()))
            if not (pr/p.name).is_file() or v(p) != v(pr/p.name): bad.append("nanoda verdicts differ for " + p.name)
        for p in sorted((D/"evidence/probe").glob("*.oxilean.json")):
            v = lambda q: (load(q)["input"]["sha256"], {k: load(q)["totals"][k] for k in ("verified", "unsupported", "rejected")})
            if not (pr/p.name).is_file() or v(p) != v(pr/p.name): bad.append("oxilean totals differ for " + p.name)
    else: print("  NOT_RUN in the replay: probe")
    print("  compared:", ", ".join(seen)); return bad if seen else ["the replay holds nothing to compare"]
def reseal(D):
    fs = sorted(p.relative_to(D).as_posix() for p in D.rglob("*") if p.is_file() and p.name != "MANIFEST.sha256" and "__pycache__" not in p.parts)
    (D/"MANIFEST.sha256").write_text("".join(f"{sha(D/f)}  {f}\n" for f in fs))
def selftest():
    def text(f, a, b):
        def g(D):
            t = (D/f).read_text(); assert a in t, (f, a); (D/f).write_text(t.replace(a, b, 1))
        return g
    def results(fn):
        def g(D):
            r = load(D/"RESULTS.json"); fn(r); (D/"RESULTS.json").write_text(json.dumps(r))
        return g
    cases = [  # name, damage, whether the manifest is rewritten to hide it
      ("log edited", text("evidence/logs/07-evidence.txt", "247,072", "247,073"), False),
      ("log edited, manifest rewritten", text("evidence/logs/07-evidence.txt", "247,072", "247,073"), True),
      ("report edited", text("REPORT.md", "three small corrections", "no corrections"), False),
      ("evidence file removed", lambda D: (D/"evidence/objects.json").unlink(), False),
      ("extra file added", lambda D: (D/"stray.txt").write_text("x"), False),
      ("failed run recorded as success", text("evidence/runs/07-evidence.json", '"exit": 0', '"exit": 1'), True),
      ("figure changed in the results only", results(lambda r: r["obligations"][3]["evidence"][0].update(value=1)), True),
      ("obligation dropped", results(lambda r: r["obligations"].pop(4)), True),
      ("unknown verdict", results(lambda r: r["obligations"][0].update(verdict="CERTIFIED")), True),
    ]
    ok = True
    for name, damage, hide in cases:
        with tempfile.TemporaryDirectory() as t:
            D = Path(t)/"c"; shutil.copytree(HERE, D, ignore=shutil.ignore_patterns("__pycache__")); damage(D)
            if hide: reseal(D)
            try: bad = seal(D) + receipts(D) + figures(D)
            except Exception as e: bad = [repr(e)]
            print("  refused " if bad else "  ACCEPTED", name, "|", bad[0][:110] if bad else ""); ok &= bool(bad)
    return [] if ok else ["a damaged candidate was accepted"]
if __name__ == "__main__":
    steps = [("seal", lambda: seal(HERE)), ("receipts", lambda: receipts(HERE)), ("figures behind the verdicts", lambda: figures(HERE))]
    a = sys.argv[1:]
    if a[:1] == ["--reseal"]: reseal(HERE); sys.exit("MANIFEST.sha256 rewritten")
    if a[:1] == ["--fresh"]: steps.append(("independent replay", lambda: fresh(HERE, Path(a[1]))))
    if a[:1] == ["--selftest"]: steps.append(("self-test with damaged copies", selftest))
    fail = 0
    for n, f in steps:
        print(n); bad = f(); fail += len(bad)
        print("  PASS" if not bad else "\n".join("  FAIL " + b for b in bad))
    print("RLT-MONOCLINIC-001E-A", "ACCEPTANCE CHECKS PASS" if not fail else "ACCEPTANCE CHECKS FAIL"); sys.exit(1 if fail else 0)
