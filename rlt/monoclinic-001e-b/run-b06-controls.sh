#!/usr/bin/env bash
# B06 adversarial contract controls, relocated interface only.
set -euo pipefail
umask 077
[[ $# == 4 ]] || { echo "Usage: $0 BRIDGE_WORKSPACE BASELINE_WORKSPACE B05_RUN B04_RUN" >&2; exit 64; }
W=$(realpath "$1")
BASE=$(realpath "$2")
B05=$(realpath "$3")
B04=$(realpath "$4")
SRC=$(cd "$(dirname "$0")" && pwd)
E="$W/ericksen"
[[ $(id -u) != 0 ]]
[[ "$B04" == "$W"/b04-relocated.* && "$B05" == "$W"/dimension-run.* ]]
grep -Fqx '8f953e130993674b5bc294119d5f782175c6363e' "$B04/candidate-pin.txt"
grep -Fqx 'B04 RELOCATED INTERFACE PASS (original Ravel consumer NOT_RUN; joint integration, B06/B07 OPEN)' "$B04/verdict.txt"
[[ $(git -C "$E" rev-parse HEAD) == 01f45c0de702b718703aeade8366584ecc1d0c2b ]]
[[ $(git -C "$BASE/run/src" rev-parse HEAD) == f3ee6f1cbee971b332490dfb650b1ba795d7d4a1 ]]
git -C "$E" diff --exit-code HEAD
sha256sum -c "$B04/b05-objects.sha256"
RUN=$(mktemp -d "$W/b06-controls.XXXXXX")
trap 'rc=$?; echo "B06 evidence: $RUN (exit $rc)"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
echo "B06 evidence: $RUN"
OBJ="$RUN/objects"
mkdir -p "$OBJ/MCMechanics" "$OBJ/MCJoin" "$RUN/negative"
export PATH="$BASE/run/toolchain/lean-4.19.0-linux/bin:$PATH"
export LEAN_NUM_THREADS=1
unset LEAN_PATH
lean --version | tee "$RUN/lean-version.txt"
git -C "$SRC" rev-parse HEAD | tee "$RUN/candidate-pin.txt"
# Regenerate the relocation from the pinned archive rather than trusting
# the retained source copies or their receipt alone.
RELOC="$RUN/relocation"
mkdir "$RELOC"
python3 "$SRC/relocate-interface.py" "$BASE" "$E" "$RELOC" | tee "$RUN/relocation.log"
cmp "$RELOC/relocation.json" "$B04/relocation.json"
cmp "$RELOC/relocation.patch" "$B04/relocation.patch"

cd "$E/lean-appendix-j"
MAIN="$E/lean/.lake/build/lib/lean"
export LEAN_PATH="$OBJ:$B04/objects:$B05/objects:$MAIN:$(lake env printenv LEAN_PATH)"
check() {
  local root=$1 module=$2 source=$3 log=$4
  lean -j1 -s 131072 --root="$root" -o "$OBJ/$module.olean" "$source" 2>&1 | tee "$RUN/$log"
  if grep -E 'sorryAx|error:|declaration uses .sorry' "$RUN/$log"; then
    echo "Forbidden diagnostic: $log"; exit 1
  fi
}
check "$RELOC/adapter" MCMechanics/EricksenStatement "$RELOC/adapter/MCMechanics/EricksenStatement.lean" adapter.log
check "$RELOC/stage-candidate" MCJoin/SmoothIsotropicInterface "$RELOC/stage-candidate/MCJoin/SmoothIsotropicInterface.lean" interface.log
check "$SRC" StageInterfaceBridge "$SRC/StageInterfaceBridge.lean" bridge.log
for name in necessity_iff_stage_smooth stage_smooth_of_interior; do
  grep -Fqx "'RLT.Monoclinic.$name' depends on axioms: [propext, Classical.choice, Quot.sound]" "$RUN/bridge.log"
done
# All eight mutant predicates must first elaborate alongside three exact
# positive contract checks. Failure here is not a negative-control pass.
check "$SRC" B06Contracts "$SRC/B06Contracts.lean" positive.log
python3 - "$RUN" <<'PY'
import json, pathlib, re, subprocess, sys
root = pathlib.Path(sys.argv[1])
neg = root / "negative"
mutants = [
    "missing_isochoric", "c3_instead_of_smooth", "missing_open_domain",
    "existential_law", "different_marked_point", "pointwise_balance",
    "global_smooth_only", "universal_pressure",
]
tests = [(m, "example : Mono.Join.Classification.SmoothIsotropic = RLT.Monoclinic.Controls." + m + " := rfl") for m in mutants]
tests += [
    ("omitted_interior", "example : Mono.Join.Classification.SmoothIsotropic := RLT.Monoclinic.stage_smooth_of_interior"),
    ("false_proof", "example : (0 : Nat) = 1 := rfl"),
]
records = []
for name, statement in tests:
    f = neg / (name + ".lean")
    f.write_text("import B06Contracts\n" + statement + "\n")
    cmd = ["lean", "-j1", "-s", "131072", "--json", "--root=" + str(neg), str(f)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (neg / (name + ".stdout.jsonl")).write_text(r.stdout)
    (neg / (name + ".stderr.log")).write_text(r.stderr)
    msgs = []
    for line in r.stdout.splitlines():
        try:
            msgs.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    errors = [m for m in msgs if m.get("severity") == "error"]
    data = "\n".join(str(m.get("data", "")) for m in errors)
    proof_line = bool(errors) and all(m.get("pos", {}).get("line") == 2 for m in errors)
    bad = re.search(r"unknown (constant|identifier|module)|object file.*does not exist|unexpected token|invalid field|failed to synthesize|sorryAx", data, re.I)
    expected = re.search(r"type mismatch|rfl|not definitionally equal|expected type", data, re.I)
    passed = r.returncode == 1 and proof_line and not bad and bool(expected) and not r.stderr.strip()
    records.append({"control": name, "expected": "refuse at proof line", "exit": r.returncode,
                    "diagnostics": errors, "stderr": r.stderr, "verdict": "PASS" if passed else "FAIL"})
    print(f"{name}: {'PASS (refused)' if passed else 'FAIL'}; exit {r.returncode}", flush=True)
    if not passed:
        print(data or r.stderr or r.stdout, flush=True)
(root / "controls.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
if not all(x["verdict"] == "PASS" for x in records):
    raise SystemExit(1)
print(f"{len(records)}/{len(records)} expected refusals")
PY
git -C "$E" diff --exit-code HEAD
git -C "$BASE/run/src" diff --exit-code HEAD -- assets/Monoclinic-Lean-056.zip
printf '%s\n' 'B06 RELOCATED CONTRACT CONTROLS PASS (original Ravel consumer NOT_RUN; joint integration and B07 OPEN)' | tee "$RUN/verdict.txt"
