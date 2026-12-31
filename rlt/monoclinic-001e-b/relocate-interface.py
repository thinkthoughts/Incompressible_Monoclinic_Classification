#!/usr/bin/env python3
"""Relocate the actual pinned Stage 056 declaration into an isolated candidate.

No edits to original source. A minimal import-only adapter lets the exact
candidate interface consume the shared Statement in the Ericksen environment.
This is not a fresh check of the original Ravel module or a joint build.
"""
import argparse
import difflib
import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("baseline", type=Path)
p.add_argument("ericksen", type=Path)
p.add_argument("run", type=Path)
a = p.parse_args()
src = a.baseline / "run/src"
stage = a.baseline / "run/x/lean"
relative = "Mechanics/MCJoin/RavelClassification.lean"
statement_rel = "Mechanics/MCMechanics/EricksenStatement.lean"
target = stage / relative
shared = stage / statement_rel
other = a.ericksen / "lean/Ericksen/Statement.lean"
archive = src / "assets/Monoclinic-Lean-056.zip"
def pin(path, expected):
    actual = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    if actual != expected:
        raise SystemExit(f"pin mismatch: {path}: {actual}")
    return actual
pins = {"stage": pin(src, "f3ee6f1cbee971b332490dfb650b1ba795d7d4a1"),
        "ericksen": pin(a.ericksen, "01f45c0de702b718703aeade8366584ecc1d0c2b")}
subprocess.run(["git", "-C", str(src), "diff", "--exit-code", "HEAD", "--", "assets/Monoclinic-Lean-056.zip"], check=True)
subprocess.run(["git", "-C", str(a.ericksen), "diff", "--exit-code", "HEAD"], check=True)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def archive_entry(z, path):
    names = [n for n in z.namelist() if n == path or n.endswith("/" + path)]
    if len(names) != 1:
        raise SystemExit(f"not a unique archive entry: {path} {names}")
    return z.read(names[0])
with zipfile.ZipFile(archive) as z:
    raw = archive_entry(z, relative)
    statement = archive_entry(z, statement_rel)
if raw != target.read_bytes():
    raise SystemExit("Ravel source differs from tracked archive")
if statement != shared.read_bytes() or statement != other.read_bytes():
    raise SystemExit("shared statement mismatch")
if sha(statement) != "fd5ceaed5b8dea0b762b4064224d451054cf389e02803b7a959dc8613dd0b3bb":
    raise SystemExit("unexpected shared statement digest")
if (stage / "Mechanics/MCJoin/SmoothIsotropicInterface.lean").exists():
    raise SystemExit("proposed module already exists")
s = raw.decode("utf-8")
starts = list(re.finditer(r"(?m)^def SmoothIsotropic\s*:\s*Prop\s*:=", s))
ends = list(re.finditer(r"(?m)^def RigidGerm\b", s))
if len(starts) != 1 or len(ends) != 1 or starts[0].start() >= ends[0].start():
    raise SystemExit("unexpected declaration boundaries")
start, end = starts[0].start(), ends[0].start()
ns = re.findall(r"(?m)^namespace\s+([^\s]+)", s[:start])
if not ns or ns[-1] != "Mono.Join.Classification":
    raise SystemExit("unexpected original namespace")
block = s[start:end]
if "ContDiffOn ℝ ∞ W Ω" not in block or not block.rstrip().endswith("Ericksen.Local.listed c"):
    raise SystemExit("unexpected definition contract")
if len(re.findall(r"(?m)^(?:def|theorem|lemma|axiom|abbrev|structure|class|instance)\s", block)) != 1:
    raise SystemExit("unexpected declarations inside relocation")
header = ("import MCMechanics.EricksenStatement\n\n"
          "namespace Mono.Join.Classification\n"
          "open Ericksen.Local\n"
          "open scoped ContDiff Topology\n"
          "noncomputable section\n\n")
leaf = header + block + "end\nend Mono.Join.Classification\n"
# The actual definition text occurs once in the candidate pair. Preserve
# every other Ravel source byte, inserting an import and removing this block.
ravel = "import MCJoin.SmoothIsotropicInterface\n" + s[:start] + s[end:]
if block in ravel or leaf.count(block) != 1:
    raise SystemExit("relocation uniqueness check failed")
root = a.run / "stage-candidate"
mod = root / "MCJoin"
mod.mkdir(parents=True, exist_ok=False)
(mod / "RavelClassification.lean").write_bytes(ravel.encode("utf-8"))
(mod / "SmoothIsotropicInterface.lean").write_bytes(leaf.encode("utf-8"))
adapter = a.run / "adapter/MCMechanics"
adapter.mkdir(parents=True, exist_ok=False)
adapter_source = "import Ericksen.Statement\n"
(adapter / "EricksenStatement.lean").write_text(adapter_source)
# Patch applies to the two candidate source files relative to Mechanics.
patch = "".join(difflib.unified_diff(s.splitlines(keepends=True), ravel.splitlines(keepends=True),
                                    fromfile="a/MCJoin/RavelClassification.lean", tofile="b/MCJoin/RavelClassification.lean"))
patch += "".join(difflib.unified_diff([], leaf.splitlines(keepends=True),
                                     fromfile="/dev/null", tofile="b/MCJoin/SmoothIsotropicInterface.lean"))
(a.run / "relocation.patch").write_bytes(patch.encode("utf-8"))
receipt = {
    "scope": "isolated relocated interface; original Stage Ravel consumer NOT_RUN",
    "pins": pins, "original_ravel_sha256": sha(raw), "shared_statement_sha256": sha(statement),
    "actual_definition_sha256": sha(block.encode("utf-8")),
    "relocated_definition_sha256": sha(block.encode("utf-8")),
    "candidate_ravel_sha256": sha(ravel.encode("utf-8")),
    "candidate_interface_sha256": sha(leaf.encode("utf-8")),
    "ericksen_adapter_sha256": sha(adapter_source.encode("utf-8")),
    "original_definition_line": s[:start].count("\n") + 1,
    "candidate_definition_count": 1,
    "note": "adapter imports existing Ericksen.Statement only, rather than defining a second Chart",
}
(a.run / "relocation.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
