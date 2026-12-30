#!/usr/bin/env python3
"""Text-level look at the seam between Stage 056 and the separate Ericksen project.

usage: interface.py CHECKOUT EXTRACTED ERICKSEN_CHECKOUT ACCOUNTING.json HYPOTHESES.json OUT.json
Compares files, names and displayed premises. No Lean runs and no implication between the two is proved here.
"""
import csv, gzip, hashlib, io, json, re, subprocess, sys
from pathlib import Path
src, ext, eri, acc, hyp, dest = map(Path, sys.argv[1:7])
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
led = list(csv.DictReader(io.StringIO(gzip.decompress((src/"lean/declarations.tsv.gz").read_bytes()).decode()), delimiter="\t"))
a, b = ext/"lean/Mechanics/MCMechanics/EricksenStatement.lean", eri/"lean/Ericksen/Statement.lean"
def names(root):
    s = set()
    for p in root.rglob("*.lean"):
        ns = []
        for l in p.read_text().splitlines():
            if m := re.match(r"namespace (\S+)", l): ns.append(m[1])
            elif (m := re.match(r"end (\S+)", l)) and ns and ns[-1] == m[1]: ns.pop()
            elif m := re.match(r"(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|protected) )*(?:theorem|lemma|def|structure|inductive|abbrev|class) ([^\s:({\[]+)", l): s.add(".".join(ns + [m[1]]))
    return s
mine = {r["name"] for r in led if r["name"].startswith("Ericksen.")}
upstream = names(eri)
files = {".".join(p.relative_to(ext/"lean").with_suffix("").parts[1:]): p for p in (ext/"lean").rglob("*.lean")}
cone, q = set(), ["MCJoin.Stage056"]
while q:
    m = q.pop()
    if m in cone: continue
    cone.add(m); q += [x for l in re.findall(r"^import +(.+)$", files[m].read_text(), re.M) for x in l.split() if x in files]
infile = {files[m].relative_to(ext/"lean").as_posix() for m in cone}
where = {r["name"]: r["file"] in infile for r in led}
h = json.loads(hyp.read_text())
morrey = h["other_named_inputs"]["Ericksen.Variable.analyticConstraintInterior"]
unf = h["isotropic"]["unfolded"]
rc = (ext/"lean/Mechanics/MCJoin/RavelClassification.lean").read_text()
stmt = a.read_text()
out = {
 "ericksen_commit": subprocess.run(["git", "-C", str(eri), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
 "statement_file": {"stage056": sha(a), "ericksen": sha(b), "identical": sha(a) == sha(b)},
 "ericksen_namespace_names_in_stage056": len(mine), "of_these_also_declared_in_ericksen_source": len(mine & upstream),
 "smoothness_of_law": {"SmoothIsotropic premise": "ContDiffOn ℝ ∞ W Ω" if "ContDiffOn ℝ ∞ W Ω →" in rc.split("def SmoothIsotropic")[1].split("def RigidGerm")[0] else "?",
    "Ericksen.Local.incompressible": "ContDiffOn ℝ 3 W Ω" if "ContDiffOn ℝ 3 W Ω →" in stmt.split("def incompressible")[1].split("def invariants")[0] else "?"},
 "ericksen_source_mentions": {k: sorted(p.relative_to(eri).as_posix() for p in eri.rglob("*.lean") if re.search(r"theorem " + k + r"\b", p.read_text()))
    for k in ("incompressible_iff_six_trial_pressures", "six_trial_smooth", "chart_classification")},
 "theorems_naming_analyticConstraintInterior": {"count": len(morrey), "inside_terminal_import_cone": sum(where[n] for n in morrey), "names": morrey},
 "theorems_with_unfolded_isotropic_premise": {"count": len(unf), "inside_terminal_import_cone": sum(where[r["name"]] for r in unf)},
 "header_examples_in_public_index": [r["name"] for r in led if r["file"] == "Mechanics/Audit.lean"],
}
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n"); print(json.dumps({k: v for k, v in out.items()}, ensure_ascii=False)[:2500])
