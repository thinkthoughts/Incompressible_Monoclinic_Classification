#!/bin/bash
# Bounded compatibility probe of two independent kernels on small Stage 056 declarations.
# usage: kernel_probe.sh AUDIT_ROOT OUTDIR
# Needs the MCJoin.FortyFour cone built, lean4export v4.19.0, RLT-RV's pinned Nanoda harness and OxiLean 0.1.7.
set -u
A=$1; O=$2; M=$A/src/build/lean056/Mechanics; mkdir -p "$O"
EXP=${LEAN4EXPORT:-$A/ref/lean4export/.lake/build/bin/lean4export}
NAN=${NANODA_PERDECL:-$A/nanoda/rlt-oxi-nanoda-perdecl}
OXI=${OXILEAN_VERIFY:-$A/ref/oxilean/target/release/oxilean-verify}
probe() { # label module constants...
  local l=$1 m=$2; shift 2
  # exports are capped at 100 MB so that the probe can never become a large export
  if [ "$m" != - ]; then (cd "$M" && ulimit -f 102400 && timeout 600 lake env "$EXP" "$m" -- "$@") > "$O/$l.ndjson" 2> "$O/$l.export.err"; fi; echo "$l export exit $? bytes $(stat -c %s "$O/$l.ndjson") sha256 $(sha256sum < "$O/$l.ndjson" | cut -c1-64)"
  head -c 400 "$O/$l.ndjson" | head -1
  printf '{"export_file_path":"%s","use_stdin":false,"permitted_axioms":["propext","Classical.choice","Quot.sound"],"unpermitted_axiom_hard_error":true,"unsafe_permit_all_axioms":false,"nat_extension":true,"string_extension":true,"num_threads":1}\n' "$O/$l.ndjson" > "$O/$l.cfg.json"
  timeout 900 "$NAN" "$O/$l.cfg.json" > "$O/$l.nanoda.jsonl" 2> "$O/$l.nanoda.err"; echo "$l nanoda exit $?"; tail -c 300 "$O/$l.nanoda.err"
  python - "$O/$l.nanoda.jsonl" "$@" <<'P'
import sys, json, collections
r=[json.loads(x) for x in open(sys.argv[1]) if x.startswith('{')]
print("nanoda verdicts", dict(collections.Counter(d.get("verdict") for d in r)), "targets", {d["name"]: d["verdict"] for d in r if d.get("name") in sys.argv[2:]})
P
  timeout 900 "$OXI" --no-color --quiet --json - "$O/$l.ndjson" > "$O/$l.oxilean.json" 2> "$O/$l.oxilean.err"; echo "$l oxilean exit $?"; head -c 900 "$O/$l.oxilean.json"; tail -c 300 "$O/$l.oxilean.err"; echo
}
probe laws MCJoin.FortyFour Mono.Mechanics.lawCount
probe polarize MCJoin.FortyFour Mono.Mechanics.sum_test_iff
probe ballmem MCJoin.FortyFour Mono.Cartesian.Ball.mem
probe semicircle MCMechanics.Semicircle Mono.Mechanics.semicircle
# negative control: 44 becomes 43 in the exported statement, so both kernels must reject the theorem
sed 's/"natVal":"44"/"natVal":"43"/' "$O/laws.ndjson" > "$O/laws-mutant.ndjson"
cmp -s "$O/laws.ndjson" "$O/laws-mutant.ndjson" && echo "MUTANT EQUALS ORIGINAL"
probe laws-mutant - Mono.Mechanics.lawCount
