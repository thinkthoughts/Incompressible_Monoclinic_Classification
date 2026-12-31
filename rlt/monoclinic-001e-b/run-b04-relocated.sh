#!/usr/bin/env bash
# B04 relocated-interface candidate only: no Lake build, no upstream edits.
set -euo pipefail
umask 077
[[ $# == 3 ]] || { echo "Usage: $0 BRIDGE_WORKSPACE BASELINE_WORKSPACE SUCCESSFUL_B05_RUN" >&2; exit 64; }
W=$(realpath "$1")
BASE=$(realpath "$2")
B05=$(realpath "$3")
SRC=$(cd "$(dirname "$0")" && pwd)
E="$W/ericksen"
[[ $(id -u) != 0 ]] || { echo "Run as non-root"; exit 64; }
[[ "$B05" == "$W"/dimension-run.* ]] || { echo "Unexpected B05 path"; exit 64; }
PREV="$B05/objects"
[[ -s "$PREV/PaperDimension.olean" && -s "$PREV/EricksenDimensionBridge.olean" ]] || { echo "B05 compiled objects missing"; exit 1; }
[[ $(git -C "$E" rev-parse HEAD) == 01f45c0de702b718703aeade8366584ecc1d0c2b ]]
git -C "$E" diff --exit-code HEAD
[[ $(df -PB1 "$HOME" | awk 'NR==2 {print $4}') -ge $((10*1024*1024*1024)) ]] || { echo "Insufficient disk reserve"; exit 1; }
RUN=$(mktemp -d "$W/b04-relocated.XXXXXX")
trap 'rc=$?; echo "B04 relocated evidence: $RUN (exit $rc)"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
echo "B04 relocated evidence: $RUN"
OBJ="$RUN/objects"
mkdir -p "$OBJ/MCMechanics" "$OBJ/MCJoin"
export PATH="$BASE/run/toolchain/lean-4.19.0-linux/bin:$PATH"
export LEAN_NUM_THREADS=1
unset LEAN_PATH
lean --version | tee "$RUN/lean-version.txt"
git -C "$SRC" rev-parse HEAD | tee "$RUN/candidate-pin.txt"
sha256sum "$PREV/PaperDimension.olean" "$PREV/EricksenDimensionBridge.olean" | tee "$RUN/b05-objects.sha256"
python3 "$SRC/relocate-interface.py" "$BASE" "$E" "$RUN" | tee "$RUN/relocation.log"

cd "$E/lean-appendix-j"
MAIN="$E/lean/.lake/build/lib/lean"
export LEAN_PATH="$OBJ:$PREV:$MAIN:$(lake env printenv LEAN_PATH)"
check() {
  local root=$1 module=$2 source=$3 log=$4
  lean -j1 -s 131072 --root="$root" -o "$OBJ/$module.olean" "$source" 2>&1 | tee "$RUN/$log"
  if grep -E 'sorryAx|error:|declaration uses .sorry' "$RUN/$log"; then
    echo "Forbidden diagnostic: $log"; exit 1
  fi
}
# Re-elaborate B03/B05 rather than accept their old proof objects by name.
check "$SRC" EricksenSmoothBridge "$SRC/EricksenSmoothBridge.lean" bridge.log
check "$SRC" EricksenConditionalClassification "$SRC/EricksenConditionalClassification.lean" conditional.log
check "$SRC" EricksenDimensionBridge "$SRC/EricksenDimensionBridge.lean" dimension.log
# Adapter owns no Ericksen declarations; it imports the shared statement.
check "$RUN/adapter" MCMechanics/EricksenStatement "$RUN/adapter/MCMechanics/EricksenStatement.lean" adapter.log
check "$RUN/stage-candidate" MCJoin/SmoothIsotropicInterface "$RUN/stage-candidate/MCJoin/SmoothIsotropicInterface.lean" interface.log
check "$SRC" StageInterfaceBridge "$SRC/StageInterfaceBridge.lean" stage-bridge.log

for item in \
  bridge.log:smooth_to_six bridge.log:smoothUniversal_iff_incompressible bridge.log:necessity_iff_smooth \
  conditional.log:conditional_smooth_necessity conditional.log:conditional_smooth_classification \
  dimension.log:ordered_dimension_proved dimension.log:smooth_necessity_of_interior dimension.log:smooth_classification_of_interior \
  stage-bridge.log:necessity_iff_stage_smooth stage-bridge.log:stage_smooth_of_interior; do
  log=$(printf '%s' "$item" | cut -d: -f1)
  name=$(printf '%s' "$item" | cut -d: -f2)
  grep -Fqx "'RLT.Monoclinic.$name' depends on axioms: [propext, Classical.choice, Quot.sound]" "$RUN/$log"
done
sha256sum -c "$RUN/b05-objects.sha256"
git -C "$E" diff --exit-code HEAD
git -C "$BASE/run/src" diff --exit-code HEAD -- assets/Monoclinic-Lean-056.zip
printf '%s\n' 'B04 RELOCATED INTERFACE PASS (original Ravel consumer NOT_RUN; joint integration, B06/B07 OPEN)' | tee "$RUN/verdict.txt"
