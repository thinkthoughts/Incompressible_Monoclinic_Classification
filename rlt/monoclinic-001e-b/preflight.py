#!/usr/bin/env python3
"""Read-only source-import preflight; not a Lean kernel check."""
import argparse
import json
import re
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("ericksen", type=Path)
p.add_argument("stage", type=Path)
p.add_argument("stage_build", type=Path)
a = p.parse_args()

def index(root, folder=None):
    base = root / folder if folder else root
    return {".".join(f.relative_to(root).with_suffix("").parts): f
            for f in base.rglob("*.lean")
            if not any(x.startswith(".") for x in f.relative_to(root).parts)}

def imports(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*import\s+(.+)$", line)
        if m:
            yield from m[1].split("--", 1)[0].split()

def closure(roots, modules):
    done, active, order, external = set(), set(), [], set()
    def visit(name):
        if name in done:
            return
        if name not in modules:
            external.add(name)
            return
        if name in active:
            raise ValueError(f"source import cycle: {name}")
        active.add(name)
        for dep in imports(modules[name]):
            visit(dep)
        active.remove(name)
        done.add(name)
        order.append(name)
    for r in roots:
        if r not in modules:
            raise ValueError(f"root not found: {r}")
        visit(r)
    return order, sorted(external)

main = a.ericksen / "lean"
app = a.ericksen / "lean-appendix-j"
ms = index(main, "Ericksen")
aps = index(app, "AppendixJ")
ins = index(app / "integration")
allmods = {**ms, **aps, **ins}
order, ext = closure(["PaperDimension", "Ericksen.IncompressibleClassificationAssembly"], allmods)

def obj(root, name):
    return (root / ".lake/build/lib/lean" / Path(*name.split("."))).with_suffix(".olean")

groups = {}
for label, mods, root in [("main", ms, main), ("appendix", aps, app), ("integration", ins, None)]:
    names = [n for n in order if n in mods]
    groups[label] = {"source_modules": len(names),
                     "existing_objects": sum(obj(root, n).is_file() for n in names) if root else None}
    if label == "integration":
        groups[label]["ordered_modules"] = names
    else:
        # Only project-level imports directly needed by another project, plus explicit main root.
        cross = {d for n in order if n not in mods for d in imports(allmods[n]) if d in mods}
        if label == "main":
            cross.add("Ericksen.IncompressibleClassificationAssembly")
        groups[label]["build_targets"] = sorted(cross)

stage_mods = {}
stage_roots = {}
for project in ("Leaves", "Twist", "Contact", "Mechanics"):
    for n, path in index(a.stage / project).items():
        if n in stage_mods:
            raise ValueError(f"duplicate stage module: {n}")
        stage_mods[n] = path
        stage_roots[n] = a.stage_build / project
stage_order, stage_ext = closure(["MCJoin.RavelClassification"], stage_mods)
stage_count = len(stage_order)
report = {"scope": "source import scan, not a proof or guaranteed Lake job count",
          "ericksen_dimension_route": groups,
          "dimension_external_imports": len(ext),
          "stage_ravel": {"source_modules": stage_count,
                          "existing_objects": sum(obj(stage_roots[n], n).is_file() for n in stage_order),
                          "external_imports": len(stage_ext)}}
print(json.dumps(report, indent=2))
