"""Run from the Makefile after verifying and unpacking the four sibling packages."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys
import shutil
from partition import parts
from check import E, L, R, read, table

P = R/"build/lean056"
C = P/"Mechanics"
if not shutil.which("lake"):
    sys.exit("Install elan, enable its shims and rerun from the repository root.")
os.environ.setdefault("LEAN_NUM_THREADS","1")
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("mode",choices=["cache","build","full"])
args=ap.parse_args()
raw=(C/"Audit.lean").read_text()
header=raw.split("#check ",1)[0]
roots=[x.split()[1] for x in header.splitlines() if x.startswith("import ")]
def lake(*args, cwd=C, **kwargs):
    subprocess.run(["lake",*args],cwd=cwd,check=True,**kwargs)
if args.mode=="cache":
    deps=P/"Leaves/.lake/packages"
    deps.mkdir(parents=True,exist_ok=True)
    for pkg in ["Twist","Contact","Mechanics"]:
        d=P/pkg/".lake/packages"
        d.parent.mkdir(exist_ok=True)
        if not d.exists() and not d.is_symlink():
            d.symlink_to("../../Leaves/.lake/packages",target_is_directory=True)
        if d.resolve()!=deps.resolve():
            sys.exit(f"Existing independent package cache at {d}. Leave it in place and skip lean-cache.")
    lake("exe","cache","get",*(L/"mathlib-imports.txt").read_text().split(),cwd=P/"Leaves")
    sys.exit()
lake("env","lean","--version")
for target in ["FlintOpening","FlintSignedBall","SorrelWindow","LockgateTest","WindlassPhysical",
               "RavelObserved","RavelClassification","Stage055","Stage056"]:
    lake("build","MCJoin."+target)
print("MCJoin.Stage056 built.",flush=True)
if args.mode=="build":
    sys.exit()
# Build every import used by Audit.lean, including earlier, separate entry points.
lake("build",*roots)
out=R/"build/lean-output"
out.mkdir(exist_ok=True)
def run(query,dest):
    tmp=dest.with_suffix(".partial")
    with tmp.open("wb") as f:
        lake("env","lean","-j1","-s","131072","--stdin",input=query.encode(),stdout=f)
    tmp.replace(dest)
for s,r in zip(parts(raw),table(E/"partitions.tsv"),strict=True):
    if sha256(s.encode()).hexdigest()!=r["sha256"]:
        sys.exit("Driver text differs from the recorded input.")
    dest=out/(r["part"].zfill(3)+".txt")
    run(s,dest)
    print("Checked",r["part"],"of 315",flush=True)
os.environ["AUDIT_KERNEL"]=str(out)
run(header+read(E/"Closure.lean.inc").decode(),out/"closure.log")
if not (out/"closure.tsv").is_file():
    sys.exit("No dependency traversal output.")
print("Fresh Lean execution completed. See build/lean-output for current results.")
