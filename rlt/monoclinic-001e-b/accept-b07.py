#!/usr/bin/env python3
"""Verify the sealed operator archives and fresh bounded B07 replay.
No extraction of archives; only registered evidence files are read."""
import argparse
import hashlib
import json
import re
import tarfile
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("home", type=Path)
p.add_argument("--fresh-b04", type=Path)
p.add_argument("--fresh-b06", type=Path)
a = p.parse_args()
if bool(a.fresh_b04) != bool(a.fresh_b06):
    p.error("both fresh directories or neither")
pins = {
    "rlt-monoclinic-001e-b-evidence.tar.gz": "fe485bca899bb785183dbe97628a359da51cfb52a4ac1c054d44d6425e05685e",
    "rlt-monoclinic-b04-evidence.tar.gz": "3e754120b9e6de395ce2ca4f1dbdf9d755c9e4f4a060215b5b4ad1b137d4c7bc",
    "rlt-monoclinic-b06-evidence.tar.gz": "e7a12d6d23a9a7bda4878c4ebbeec275a7a2a34b86a374a032b8216eef73c805",
}
def require(ok, msg):
    if not ok:
        raise SystemExit(msg)
def read_archive(name):
    path = a.home / name
    require(hashlib.sha256(path.read_bytes()).hexdigest() == pins[name], f"archive digest mismatch: {name}")
    with tarfile.open(path, "r:gz") as t:
        files = {}
        for m in t.getmembers():
            n = m.name.removeprefix("./")
            require(not Path(n).is_absolute() and ".." not in Path(n).parts, f"unsafe path {n}")
            require(m.isdir() or m.isfile(), f"unexpected archive member {n}")
            require("objects" not in Path(n).parts, f"objects unexpectedly included: {n}")
            if m.isfile():
                require(n not in files, f"duplicate archive entry {n}")
                files[n] = t.extractfile(m).read()
        print(f"{name}: digest PASS ({len(files)} files)")
        return files
old, b04, b06 = [read_archive(n) for n in pins]
b05_prefix = "dimension-run.XJ4Og4/"
b04_prefix = "b04-relocated.5GR5QF/"
b06_prefix = "b06-controls.qcshwY/"
def axiom_lines(log, names):
    lines = log.decode().splitlines()
    require(not re.search(r"sorryAx|error:|declaration uses .sorry", log.decode()), "forbidden diagnostic")
    for name in names:
        want = f"'RLT.Monoclinic.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
        require(lines.count(want) == 1, f"missing or duplicate axiom report: {name}")
axiom_lines(old[b05_prefix+"bridge.log"], ["smooth_to_six", "smoothUniversal_iff_incompressible", "necessity_iff_smooth"])
axiom_lines(old[b05_prefix+"conditional.log"], ["conditional_smooth_necessity", "conditional_smooth_classification"])
axiom_lines(old[b05_prefix+"dimension-bridge.log"], ["ordered_dimension_proved", "smooth_necessity_of_interior", "smooth_classification_of_interior"])
new_names = ["necessity_iff_stage_smooth", "stage_smooth_of_interior"]
axiom_lines(b04[b04_prefix+"stage-bridge.log"], new_names)
axiom_lines(b06[b06_prefix+"bridge.log"], new_names)
require(b04[b04_prefix+"candidate-pin.txt"].decode().strip() == "8f953e130993674b5bc294119d5f782175c6363e", "B04 pin mismatch")
require(b06[b06_prefix+"candidate-pin.txt"].decode().strip() == "c27d37240b384e8e53e36315ba9f865eccc4fbc1", "B06 pin mismatch")
b04_verdict = b"B04 RELOCATED INTERFACE PASS (original Ravel consumer NOT_RUN; joint integration, B06/B07 OPEN)\n"
b06_verdict = b"B06 RELOCATED CONTRACT CONTROLS PASS (original Ravel consumer NOT_RUN; joint integration and B07 OPEN)\n"
require(b04[b04_prefix+"verdict.txt"] == b04_verdict, "B04 verdict mismatch")
require(b06[b06_prefix+"verdict.txt"] == b06_verdict, "B06 verdict mismatch")
rel = json.loads(b04[b04_prefix+"relocation.json"])
require(rel["actual_definition_sha256"] == rel["relocated_definition_sha256"] and rel["candidate_definition_count"] == 1, "relocation receipt mismatch")
require(rel["shared_statement_sha256"] == "fd5ceaed5b8dea0b762b4064224d451054cf389e02803b7a959dc8613dd0b3bb", "statement digest mismatch")
require(b04[b04_prefix+"relocation.json"] == b06[b06_prefix+"relocation/relocation.json"], "B04/B06 relocation JSON mismatch")
require(b04[b04_prefix+"relocation.patch"] == b06[b06_prefix+"relocation/relocation.patch"], "B04/B06 relocation patch mismatch")
control_names = ["missing_isochoric", "c3_instead_of_smooth", "missing_open_domain",
                 "existential_law", "different_marked_point", "pointwise_balance",
                 "global_smooth_only", "universal_pressure", "omitted_interior", "false_proof"]
def controls(raw):
    rows = json.loads(raw)
    require([r["control"] for r in rows] == control_names, "control roster mismatch")
    for r in rows:
        require(r["verdict"] == "PASS" and r["exit"] == 1 and not r["stderr"].strip(), f"incorrect control verdict {r['control']}")
        errs = r["diagnostics"]
        require(errs and all(e.get("severity") == "error" and e.get("pos", {}).get("line") == 2 for e in errs), f"wrong diagnostics {r['control']}")
        msg = "\n".join(str(e.get("data", "")) for e in errs)
        require(re.search(r"type mismatch|rfl|not definitionally equal|expected type", msg, re.I), f"unexpected proof diagnostic {r['control']}")
        require(not re.search(r"unknown (constant|identifier|module)|object file.*does not exist|unexpected token|invalid field|failed to synthesize|sorryAx", msg, re.I), f"invalid negative control {r['control']}")
    return [(r["control"], r["exit"], r["verdict"]) for r in rows]
reference_controls = controls(b06[b06_prefix+"controls.json"])
print("Archived verdicts, ten axiom reports, ten proof-line refusals and relocation receipt: PASS")
if a.fresh_b04:
    for file in ["relocation.json", "relocation.patch", "stage-bridge.log", "candidate-pin.txt", "verdict.txt"]:
        require((a.fresh_b04/file).read_bytes() == b04[b04_prefix+file], f"fresh B04 differs: {file}")
    for file in ["relocation/relocation.json", "relocation/relocation.patch", "candidate-pin.txt", "verdict.txt"]:
        require((a.fresh_b06/file).read_bytes() == b06[b06_prefix+file], f"fresh B06 differs: {file}")
    require(controls((a.fresh_b06/"controls.json").read_bytes()) == reference_controls, "fresh control comparison mismatch")
    axiom_lines((a.fresh_b04/"bridge.log").read_bytes(), ["smooth_to_six", "smoothUniversal_iff_incompressible", "necessity_iff_smooth"])
    axiom_lines((a.fresh_b04/"conditional.log").read_bytes(), ["conditional_smooth_necessity", "conditional_smooth_classification"])
    axiom_lines((a.fresh_b04/"dimension.log").read_bytes(), ["ordered_dimension_proved", "smooth_necessity_of_interior", "smooth_classification_of_interior"])
    axiom_lines((a.fresh_b04/"stage-bridge.log").read_bytes(), new_names)
    axiom_lines((a.fresh_b06/"bridge.log").read_bytes(), new_names)
    print("Fresh relocation, ten theorem axiom reports and ten expected refusals: PASS")
    print("B07 BOUNDED ACCEPTANCE PASS (reused upstream objects; original Ravel and joint integration NOT_RUN)")
else:
    print("Archive custody PASS; fresh bounded acceptance NOT_RUN")
