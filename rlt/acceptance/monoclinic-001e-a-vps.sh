#!/usr/bin/env bash
# Reviewer-side bounded acceptance; the developer candidate remains untouched.
set -euo pipefail
umask 077
PIN=28e7fd4f524c5db15ff266bed321ad9a6712523d
REPO=$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)
[[ $(id -u) != 0 ]] || { echo "Run as a non-root user"; exit 64; }
command -v uv >/dev/null
PYTHON=$(uv python find 3.12)
export PYTHON
"$PYTHON" -c 'import sys, ensurepip; assert sys.version_info[:2] == (3, 12); print(sys.version)'
df -h "$HOME"
free -h
[[ $(df -PB1 "$HOME" | awk 'NR==2 {print $4}') -ge $((28*1024*1024*1024)) ]] || { echo "Insufficient disk reserve"; exit 1; }
# Only resume an early stop before successful evidence replay; keep original receipts.
if [[ $# == 2 && $1 == --resume ]]; then
  W=$(realpath -e "$2")
  [[ -x "$W/run/venv/bin/python" && -f "$W/run/evidence/runs/07-evidence.json" ]]
  [[ ! -e "$W/run/evidence/runs/08-review.json" ]]
  [[ $(git -C "$W/source" rev-parse HEAD) == "$PIN" ]]
  ARCHIVE=$(mktemp -d "$W/attempt-07-failed.XXXXXX")
  cp -a "$W/run/evidence" "$ARCHIVE/"
  [[ ! -f "$W/evidence.log" ]] || cp -a "$W/evidence.log" "$ARCHIVE/"
  echo "Previous attempt preserved at: $ARCHIVE"
  RESUME=1
elif [[ $# == 0 ]]; then
  W=$(mktemp -d "$HOME/rlt-monoclinic-001e-a.XXXXXX")
  RESUME=0
else
  echo "Usage: $0 [--resume EXISTING_WORKSPACE]" >&2
  exit 64
fi
trap 'rc=$?; echo "Evidence retained at: $W (exit $rc)"' EXIT
echo "Acceptance workspace: $W"
if [[ $RESUME == 0 ]]; then
  git -C "$REPO" worktree add --detach "$W/source" "$PIN"
fi
[[ $(git -C "$W/source" rev-parse HEAD) == "$PIN" ]]
cd "$W/source/rlt/monoclinic-001e-a"
"$PYTHON" scripts/accept.py
"$PYTHON" scripts/accept.py --selftest
# replay.sh uses PYTHON to bootstrap the venv; make must use the venv itself.
export MAKEFLAGS="PYTHON=$W/run/venv/bin/python"
if [[ $RESUME == 1 ]]; then
  "$W/run/venv/bin/python" -c 'import zstandard; print("venv zstandard", zstandard.__version__)'
fi
bash scripts/replay.sh "$W/run" evidence | tee "$W/evidence.log"
PYTHON="$W/run/venv/bin/python"
export PYTHON
PATH="$W/run/venv/bin:$PATH" XDG_CACHE_HOME="$W/run/cache" MATHLIB_CACHE_DIR="$W/run/cache/mathlib" \
  "$PYTHON" scripts/record.py "$W/run/evidence" 09-check "$W/run/src" -- make check
bash scripts/replay.sh "$W/run" calculations cone | tee "$W/replay.log"
"$PYTHON" - "$W/run/evidence" <<'PY'
import hashlib, json, os, sys
from pathlib import Path
E = Path(sys.argv[1])
names = "integrity accounting hypotheses interface controls replays fresh_cone objects".split()
labels = """01-fetch 01b-fetch-ericksen 02-manifest 03-venv 04-environment
05-lean-index 06-lean-source 07-evidence 08-review 09-check 10-replay
11-account 12-hypotheses 13-controls 14-compare-replays 15-interface
16-integrity 20-toolchain 21-lean-unpack 22-lean-cache 23-lake-fortyfour
28-fresh-cone 30-objects""".split()
for name in names:
    json.loads((E / (name + ".json")).read_text())
for label in labels:
    r = json.loads((E / "runs" / (label + ".json")).read_text())
    expected = 1 if label == "11-account" else 0
    log = "logs/" + label + ".txt"
    if not (r["label"] == label and r["exit"] == expected and
            r["timed_out"] is False and r["uid"] == os.getuid() != 0 and r["log"] == log):
        sys.exit(f"Unexpected receipt: {label}")
    data = (E / log).read_bytes()
    if len(data) != r["log_bytes"] or hashlib.sha256(data).hexdigest() != r["log_sha256"]:
        sys.exit(f"Log integrity failure: {label}")
print(f"Strict completeness: {len(names)} evidence files, {len(labels)} receipts PASS")
PY
"$PYTHON" scripts/accept.py --fresh "$W/run/evidence"
echo "BOUNDED VPS ACCEPTANCE PASS (independent-kernel probes and full Lean build not run)"
