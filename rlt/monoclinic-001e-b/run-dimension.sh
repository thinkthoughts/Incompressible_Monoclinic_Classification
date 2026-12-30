#!/usr/bin/env bash
# B05 targeted Appendix J composition. Run on the existing isolated bridge workspace.
set -euo pipefail
umask 077
[[ $# == 2 ]] || { echo "Usage: $0 BRIDGE_WORKSPACE BASELINE_WORKSPACE" >&2; exit 64; }
W=$(realpath "$1")
BASE=$(realpath "$2")
SRC=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
E="$W/ericksen"
PIN=01f45c0de702b718703aeade8366584ecc1d0c2b
[[ $(id -u) != 0 ]]
[[ $(git -C "$E" rev-parse HEAD) == "$PIN" ]]
git -C "$E" diff --exit-code HEAD
[[ $(df -PB1 "$HOME" | awk 'NR==2 {print $4}') -ge $((45*1024*1024*1024)) ]] || { echo "Insufficient free disk (45 GiB floor)"; exit 1; }
export PATH="$BASE/run/toolchain/lean-4.19.0-linux/bin:$PATH"
export LEAN_NUM_THREADS=1
unset LEAN_PATH
RUN=$(mktemp -d "$W/dimension-run.XXXXXX")
trap 'rc=$?; echo "Dimension evidence: $RUN (exit $rc)"' EXIT
echo "Dimension evidence: $RUN"
OBJ="$RUN/objects"
mkdir -p "$OBJ"
lean --version | tee "$RUN/lean-version.txt"
python3 "$SRC/preflight.py" "$E" "$BASE/run/x/lean" "$BASE/run/src/build/lean056" | tee "$RUN/preflight.json"
python3 - "$RUN/preflight.json" "$RUN" <<'PY'
import json, sys
from pathlib import Path
p=Path(sys.argv[2])
g=json.loads(Path(sys.argv[1]).read_text())["ericksen_dimension_route"]
for k, field in [("main","build_targets"),("appendix","build_targets"),("integration","ordered_modules")]:
    xs=g[k][field]
    if not xs: raise SystemExit(f"empty {k} target set")
    (p/(k+".txt")).write_text("\n".join(xs)+"\n")
PY
mapfile -t M < "$RUN/main.txt"
mapfile -t A < "$RUN/appendix.txt"
mapfile -t I < "$RUN/integration.txt"

cd "$E/lean"
lake build "${M[@]}" 2>&1 | tee "$RUN/main-build.log"
lake env lean --root="$SRC" -o "$OBJ/EricksenSmoothBridge.olean" "$SRC/EricksenSmoothBridge.lean" 2>&1 | tee "$RUN/bridge.log"
lake env bash -c 'export LEAN_PATH="$1:$LEAN_PATH"; lean --root="$2" -o "$1/EricksenConditionalClassification.olean" "$2/EricksenConditionalClassification.lean"' bash "$OBJ" "$SRC" 2>&1 | tee "$RUN/conditional.log"

cd "$E/lean-appendix-j"
lake exe cache get 2>&1 | tee "$RUN/appendix-cache.log"
lake build "${A[@]}" 2>&1 | tee "$RUN/appendix-build.log"
MAIN="$E/lean/.lake/build/lib/lean"
export LEAN_PATH="$OBJ:$MAIN:$(lake env printenv LEAN_PATH)"
for m in "${I[@]}"; do
  echo "Checking $m"
  lean -s 131072 --root=integration -o "$OBJ/$m.olean" "integration/$m.lean" 2>&1 | tee "$RUN/integration-$m.log"
done
lean -s 131072 --root="$SRC" -o "$OBJ/EricksenDimensionBridge.olean" "$SRC/EricksenDimensionBridge.lean" 2>&1 | tee "$RUN/dimension-bridge.log"
for f in "$RUN/bridge.log" "$RUN/conditional.log" "$RUN/dimension-bridge.log"; do
  if grep -E 'sorryAx|error:|declaration uses .sorry' "$f"; then
    echo "Forbidden diagnostic: $f"; exit 1
  fi
done
for name in ordered_dimension_proved smooth_necessity_of_interior smooth_classification_of_interior; do
  grep -Fqx "'RLT.Monoclinic.$name' depends on axioms: [propext, Classical.choice, Quot.sound]" "$RUN/dimension-bridge.log"
done
git -C "$E" diff --exit-code HEAD
echo "B05 APPENDIX J COMPOSITION PASS (Stage 056 interface and independent acceptance remain open)"
