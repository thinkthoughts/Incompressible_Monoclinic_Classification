#!/usr/bin/env bash
# B07 bounded acceptance: pinned source worktrees, fresh B04/B06 replay,
# existing previously built upstream dependency objects. No cold build.
set -euo pipefail
umask 077
[[ $# == 3 ]] || { echo "Usage: $0 BRIDGE_WORKSPACE BASELINE_WORKSPACE SUCCESSFUL_B05_RUN" >&2; exit 64; }
W=$(realpath "$1")
BASE=$(realpath "$2")
B05=$(realpath "$3")
SRC=$(cd "$(dirname "$0")" && pwd)
[[ $(id -u) != 0 ]]
[[ "$B05" == "$W"/dimension-run.* ]]
[[ $(df -PB1 "$HOME" | awk 'NR==2 {print $4}') -ge $((10*1024*1024*1024)) ]] || { echo "Insufficient disk reserve"; exit 1; }
RUN=$(mktemp -d "$W/b07-acceptance.XXXXXX")
trap 'rc=$?; echo "B07 acceptance evidence: $RUN (exit $rc)"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
echo "B07 acceptance evidence: $RUN"
git -C "$SRC" rev-parse HEAD | tee "$RUN/acceptance-pin.txt"
python3 "$SRC/accept-b07.py" "$HOME" | tee "$RUN/archive-check.log"
git -C "$W/rlt" worktree add --detach "$RUN/b04-source" 8f953e130993674b5bc294119d5f782175c6363e
git -C "$W/rlt" worktree add --detach "$RUN/b06-source" c27d37240b384e8e53e36315ba9f865eccc4fbc1
bash "$RUN/b04-source/rlt/monoclinic-001e-b/run-b04-relocated.sh" "$W" "$BASE" "$B05" 2>&1 | tee "$RUN/fresh-b04.log"
B04=$(sed -n 's/^B04 relocated evidence: \(.*\) (exit 0)$/\1/p' "$RUN/fresh-b04.log")
[[ -n "$B04" && "$B04" == "$W"/b04-relocated.* && -f "$B04/verdict.txt" ]]
bash "$RUN/b06-source/rlt/monoclinic-001e-b/run-b06-controls.sh" "$W" "$BASE" "$B05" "$B04" 2>&1 | tee "$RUN/fresh-b06.log"
B06=$(sed -n 's/^B06 evidence: \(.*\) (exit 0)$/\1/p' "$RUN/fresh-b06.log")
[[ -n "$B06" && "$B06" == "$W"/b06-controls.* && -f "$B06/verdict.txt" ]]
printf 'B04\t%s\nB06\t%s\n' "$B04" "$B06" | tee "$RUN/fresh-paths.tsv"
python3 "$SRC/accept-b07.py" "$HOME" --fresh-b04 "$B04" --fresh-b06 "$B06" | tee "$RUN/comparison.log"
git -C "$W/rlt" worktree remove "$RUN/b04-source"
git -C "$W/rlt" worktree remove "$RUN/b06-source"
printf '%s\n' 'B07 BOUNDED ACCEPTANCE PASS (reused upstream objects; original Ravel and joint integration NOT_RUN)' | tee "$RUN/verdict.txt"
