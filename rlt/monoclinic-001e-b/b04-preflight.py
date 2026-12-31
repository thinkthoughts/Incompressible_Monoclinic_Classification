#!/usr/bin/env python3
"""B04 read-only archive type/ownership scan. Not a Lean proof or acceptance."""
import argparse
import collections
import csv
import gzip
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path
import zstandard

p = argparse.ArgumentParser()
p.add_argument("baseline", type=Path)
p.add_argument("ericksen", type=Path)
p.add_argument("output", type=Path)
a = p.parse_args()
src = a.baseline / "run/src"
stage = a.baseline / "run/x/lean"
prints = a.baseline / "run/x/prints/transcripts"
build = src / "build/lean056"
def pin(root, expected):
    actual = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    if actual != expected:
        raise SystemExit(f"pin mismatch: {root}: {actual}")
    return actual
pins = {
    "stage": pin(src, "f3ee6f1cbee971b332490dfb650b1ba795d7d4a1"),
    "ericksen": pin(a.ericksen, "01f45c0de702b718703aeade8366584ecc1d0c2b"),
}
def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
statement = stage / "Mechanics/MCMechanics/EricksenStatement.lean"
other = a.ericksen / "lean/Ericksen/Statement.lean"
expected = "fd5ceaed5b8dea0b762b4064224d451054cf389e02803b7a959dc8613dd0b3bb"
if digest(statement) != expected or digest(other) != expected:
    raise SystemExit("shared statement digest mismatch")
mods = {}
for project in ("Leaves", "Twist", "Contact", "Mechanics"):
    for f in (stage / project).rglob("*.lean"):
        rel = f.relative_to(stage / project)
        m = ".".join(rel.with_suffix("").parts)
        if m in mods:
            raise SystemExit(f"duplicate module: {m}")
        mods[m] = (f, project)
def imports(f):
    for line in f.read_text().splitlines():
        m = re.match(r"^\s*import\s+(.+)$", line)
        if m:
            yield from m[1].split("--", 1)[0].split()
deps = {m: tuple(x for x in imports(f) if x in mods) for m, (f, _) in mods.items()}
def cone(root):
    seen, todo = set(), [root]
    while todo:
        m = todo.pop()
        if m not in seen:
            seen.add(m)
            todo.extend(deps[m])
    return seen
def present(m):
    f, project = mods[m]
    return (build / project / ".lake/build/lib/lean" / Path(*m.split("."))).with_suffix(".olean").is_file()
root = "MCJoin.RavelClassification"
ravel = cone(root)
def module_of(file):
    return ".".join(Path(file).with_suffix("").parts[1:])
def coverage(m):
    if m not in mods:
        return None
    c = cone(m)
    union = c | ravel
    return {
        "module": m, "in_ravel": m in ravel,
        "source_modules": len(c), "missing_objects": sum(not present(x) for x in c),
        "added_to_ravel": len(c - ravel),
        "union_missing_objects": sum(not present(x) for x in union),
    }

rows = list(csv.DictReader(io.StringIO(gzip.decompress((src / "lean/declarations.tsv.gz").read_bytes()).decode()), delimiter="\t"))
groups = collections.defaultdict(list)
for r in rows:
    groups[int(r["part"])].append(r)
matches = collections.defaultdict(list)
name_re = re.compile(r"six.*(?:trial|press|law|classif|germ|correspond|balance)|(?:necessity|incompressible|classif|balance).*six|ordered.*dimension|analyticConstraintInterior|SmoothIsotropic", re.I)
for i, rs in sorted(groups.items()):
    ls = zstandard.ZstdDecompressor().decompress((prints / f"{i:03}.zst").read_bytes(), max_output_size=1<<31).decode().split("\n")
    for r in rs:
        name = r["name"]
        typ = "\n".join(ls[int(r["type_line"])-1:int(r["print_line"])-1]).strip()
        flat = " ".join(typ.split())
        tags = []
        if name_re.search(name):
            tags.append("name")
        if r["kind"] == "theorem":
            inc = bool(re.search(r"\b(?:Ericksen\.Local\.)?incompressible\b", flat))
            listed = bool(re.search(r"\b(?:Ericksen\.Local\.)?listed\b", flat))
            six = bool(re.search(r"Fin 6\b|sixTrialEnergy|sixTrial|finiteSix|sixPressure|sixResponse", flat))
            pressure = bool(re.search(r"pressureBalances|divergence|pressure", flat, re.I))
            if inc and listed:
                tags.append("incompressible_listed")
            if inc and six and pressure:
                tags.append("six_balance_incompressible")
            if "Ericksen.Local.necessity" in flat and ("analyticConstraintInterior" in flat or "SmoothIsotropic" in flat):
                tags.append("necessity_interface")
            if "analyticConstraintInterior" in flat and listed:
                tags.append("interior_classification")
            if "orderedSpectralDimensionBound" in flat:
                tags.append("dimension_input")
        if tags:
            item = {"name": name, "kind": r["kind"], "source": r["file"] + ":" + r["line"],
                    "module": module_of(r["file"]), "type": typ}
            for tag in tags:
                matches[tag].append(item)
# The archive declaration index is stronger than a source-name grep, but types
# can hide equivalent predicates behind different definitions.
for tag, items in matches.items():
    cache = {}
    for item in items:
        m = item["module"]
        if m not in cache:
            cache[m] = coverage(m)
        item["coverage"] = cache[m]
indexed = {r["name"]: r for r in rows}
seam = indexed.get("Mono.Join.Classification.SmoothIsotropic")
if not seam or module_of(seam["file"]) != root:
    raise SystemExit("actual Stage 056 interface not located")
raw = (mods[root][0]).read_text()
block = raw.split("def SmoothIsotropic", 1)[1].split("def RigidGerm", 1)[0]
out = {
    "scope": "archived type and source import scan; NOT_RUN kernel; names/types are candidate filters, not exhaustive logical search",
    "pins": pins,
    "shared_statement_sha256": expected,
    "actual_interface_source": "def SmoothIsotropic" + block,
    "ravel": coverage(root),
    "archive_rows": len(rows),
    "matches": dict(matches),
}
a.output.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({k: v for k, v in out.items() if k not in ("matches", "actual_interface_source")}, indent=2))
for tag, items in sorted(matches.items()):
    print(f"\n{tag}: {len(items)}")
    items = sorted(items, key=lambda x: (not bool(x["coverage"] and x["coverage"]["in_ravel"]), x["name"]))
    for item in items[:25]:
        c = item["coverage"]
        print(f"  {item['name']} | {item['source']} | in Ravel={c['in_ravel'] if c else '?'}")
        if tag in ("six_balance_incompressible", "necessity_interface", "incompressible_listed"):
            print("    " + " ".join(item["type"].split())[:1500])
    if len(items) > 25:
        print("  (remaining entries in JSON)")
print(f"\nFull candidate types and coverage: {a.output}")
