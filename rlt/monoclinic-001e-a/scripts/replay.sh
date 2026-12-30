#!/bin/bash
# RLT-MONOCLINIC-001E-A replay from an empty directory. Run as a NON-ROOT user.
#
#   bash replay.sh ROOT evidence        integrity, upstream checks, accounting, premises, controls   ~4 min, 1.5 GB
#   bash replay.sh ROOT calculations    all 24 calculation groups                                    ~11 min
#   bash replay.sh ROOT cone            Lean 4.19.0, mathlib cache, the 83-module Theorem 11.2 cone  ~12 min, 7 GB
#   bash replay.sh ROOT kernels         Nanoda and OxiLean on four small exports (tools by environment)
#
# Stages run in this order and each can be given alone afterwards. Nothing outside ROOT is written.
# This script never starts `make lean` or `make lean-full`.
# Needs git, curl, make, g++ with C++17, Python 3.12 with venv. Set PYTHON if python3.12 has another name.
set -euo pipefail
[ "$(id -u)" != 0 ] || { echo "start this as a non-root user" >&2; exit 64; }
[ $# -ge 2 ] || { sed -n '2,14p' "$0"; exit 64; }
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; ROOT=$(cd "$1" && pwd); shift
PY=${PYTHON:-python3.12}; EV=$ROOT/evidence; mkdir -p "$EV"
SHA=f3ee6f1cbee971b332490dfb650b1ba795d7d4a1
ESHA=01f45c0de702b718703aeade8366584ecc1d0c2b
TC=$ROOT/toolchain/lean-4.19.0-linux
export PATH="$ROOT/venv/bin:$TC/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 LANG=C.UTF-8 XDG_CACHE_HOME="$ROOT/cache" MATHLIB_CACHE_DIR="$ROOT/cache/mathlib"
rec() { local l=$1 d=$2; shift 2; "$PY" "$HERE/record.py" "$EV" "$l" "$d" -- "$@"; }
VP=$ROOT/venv/bin/python
fetch() { rec "$1" "$ROOT" bash -c "git init -q '$2' && cd '$2' && git fetch -q --depth 1 '$3' $4 && git checkout -q --detach FETCH_HEAD && [ \$(git rev-parse HEAD) = $4 ]"; }
for stage in "$@"; do case $stage in
evidence)
  [ -d "$ROOT/src" ] || fetch 01-fetch src https://github.com/johndtuesday/Incompressible_Monoclinic_Classification $SHA
  rec 02-manifest "$ROOT/src" "$PY" -I scripts/manifest.py
  [ -x "$VP" ] || rec 03-venv "$ROOT" bash -c "$PY -m venv venv && venv/bin/pip install -q -r src/requirements.txt -r src/lean/requirements.txt && venv/bin/pip freeze"
  rec 04-environment "$ROOT" bash -c "uname -a; nproc; free -b; df -B1 .; python --version; make --version | head -1; g++ --version | head -1; git --version"
  rec 05-lean-index "$ROOT/src" make lean-index
  rec 06-lean-source "$ROOT/src" make lean-source
  rec 07-evidence "$ROOT/src" make evidence
  rec 08-review "$ROOT/src" make review
  if [ ! -d "$ROOT/x" ]; then mkdir "$ROOT/x"; for a in Lean:lean Prints:prints Kernel:kernel; do "$PY" -I -m zipfile -e "$ROOT/src/assets/Monoclinic-${a%%:*}-056.zip" "$ROOT/x/${a##*:}"; done; fi
  [ -d "$ROOT/ericksen" ] || fetch 01b-fetch-ericksen ericksen https://github.com/johndtuesday/Ericksen_Classification $ESHA
  rec 16-integrity "$ROOT" "$VP" -I "$HERE/integrity.py" src x evidence/integrity.json
  rec 11-account "$ROOT" "$VP" -I "$HERE/account.py" src x evidence/accounting.json || true   # exit 1 = the reported mismatch
  rec 12-hypotheses "$ROOT" "$VP" -I "$HERE/hypotheses.py" src x evidence/hypotheses.json
  rec 15-interface "$ROOT" "$VP" -I "$HERE/interface.py" src x ericksen evidence/accounting.json evidence/hypotheses.json evidence/interface.json
  rec 13-controls "$ROOT" "$VP" -I "$HERE/controls.py" src mut evidence/controls.json ;;
calculations)
  rec 10-replay "$ROOT/src" make replay
  rec 14-compare-replays "$ROOT" "$VP" -I "$HERE/compare_replays.py" src evidence/replays.json ;;
cone)
  if [ ! -d "$TC" ]; then
    rec 20-toolchain "$ROOT" bash -c 'mkdir -p toolchain && curl -sSfL -o toolchain/lean.tar.zst https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst && echo "6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe  toolchain/lean.tar.zst" | sha256sum -c - && python -c "
import zstandard,tarfile
tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(open(\"toolchain/lean.tar.zst\",\"rb\")),mode=\"r|\").extractall(\"toolchain\",filter=\"tar\")" && toolchain/lean-4.19.0-linux/bin/lean --version'
  fi
  rec 21-lean-unpack "$ROOT/src" make lean-unpack
  rec 22-lean-cache "$ROOT/src" make lean-cache
  rec 23-lake-fortyfour "$ROOT/src/build/lean056/Mechanics" env LEAN_NUM_THREADS=1 lake build MCJoin.FortyFour
  rec 28-fresh-cone "$ROOT" "$VP" -I "$HERE/fresh_cone.py" src x MCJoin.FortyFour evidence/fresh_cone.json
  rec 30-objects "$ROOT" "$VP" -I "$HERE/objects.py" src evidence/objects.json ;;
kernels)
  : "${LEAN4EXPORT:?path of lean4export built at tag v4.19.0}" "${NANODA_PERDECL:?path of the RLT-RV rlt-oxi-nanoda-perdecl}" "${OXILEAN_VERIFY:?path of oxilean-verify 0.1.7}"
  export LEAN4EXPORT NANODA_PERDECL OXILEAN_VERIFY
  rec 29-kernel-probe "$ROOT" bash "$HERE/kernel_probe.sh" "$ROOT" "$ROOT/probe"
  mkdir -p "$EV/probe"; cp "$ROOT"/probe/*.oxilean.json "$ROOT"/probe/*.nanoda.jsonl "$EV/probe/" ;;
*) echo "unknown stage $stage" >&2; exit 64 ;;
esac; done
echo "Done. Compare with the sealed candidate: python accept.py --fresh $EV"
