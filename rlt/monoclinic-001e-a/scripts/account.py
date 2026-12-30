#!/usr/bin/env python3
"""Independent accounting of the Stage 056 public index, source, transcripts and closure.

usage: account.py CHECKOUT EXTRACTED OUT.json
CHECKOUT is the pinned repository. EXTRACTED holds lean/, prints/ and kernel/ from the three
ZIPs. Nothing is imported from upstream code. Every count is recomputed from the data and is
compared with the upstream-reported value; a mismatch is reported, never adjusted.
"""
import collections, csv, datetime, gzip, hashlib, io, json, re, sys
from pathlib import Path
import zstandard

src, ext, dest = map(Path, sys.argv[1:4])
L = src / "lean"
csv.field_size_limit(1 << 30)
def tsv(p):
    b = p.read_bytes()
    b = gzip.decompress(b) if p.suffix == ".gz" else b
    return list(csv.DictReader(io.StringIO(b.decode()), delimiter="\t"))
def sha(b): return hashlib.sha256(b).hexdigest()

out, checks = {}, []
def check(name, got, expected):
    checks.append({"check": name, "observed": got, "expected": expected, "agree": got == expected})

# --- source tree and import graph, from the Lean text itself
root = ext / "lean"
files = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}
lean = {k: v for k, v in files.items() if k.endswith(".lean")}
mod = {".".join(Path(k).with_suffix("").parts[1:]): k for k in lean}
check("Lean files", len(lean), 12500)
check("configuration and pin files", len(files) - len(lean), 12)
check("module names unique across projects", len(mod), len(lean))
text = {m: lean[k].read_text() for m, k in mod.items()}
def strip(t):
    # remove nested block comments, line comments and string literals
    r, i, d = [], 0, 0
    while i < len(t):
        two = t[i:i+2]
        if two == "/-": d += 1; i += 2; continue
        if two == "-/" and d: d -= 1; i += 2; continue
        if d:
            if t[i] == "\n": r.append("\n")
            i += 1; continue
        if two == "--":
            while i < len(t) and t[i] != "\n": i += 1
            continue
        if t[i] == '"':
            i += 1
            while i < len(t) and t[i] != '"': i += 2 if t[i] == "\\" else 1
            i += 1; r.append('""'); continue
        r.append(t[i]); i += 1
    return "".join(r)
code = {m: strip(t) for m, t in text.items()}
imports = {m: [x for l in re.findall(r"^import +(.+)$", c, re.M) for x in l.split()] for m, c in code.items()}
inner = {m: [x for x in v if x in mod] for m, v in imports.items()}
external = sorted({x for v in imports.values() for x in v if x not in mod})
def closure(*r):
    s, q = set(), list(r)
    while q:
        n = q.pop()
        if n not in s: s.add(n); q += inner[n]
    return s
allm = closure("Audit")
check("modules reachable from Audit (driver excluded)", len(allm) - 1, 12499)
term = closure("MCJoin.Stage056")
state, order = {}, []
def acyclic():
    for r in mod:
        st = [(r, 0)]
        while st:
            n, i = st.pop()
            if i == 0:
                if state.get(n) == 2: continue
                if state.get(n) == 1: return False
                state[n] = 1
            if i < len(inner[n]):
                st.append((n, i + 1)); c = inner[n][i]
                if state.get(c) == 1: return False
                if state.get(c) != 2: st.append((c, 0))
            else: state[n] = 2
    return True
check("import graph acyclic", acyclic(), True)
proj = {m: k.split("/")[0] for m, k in mod.items()}
out["projects"] = {p: {"lean_files": sum(v == p for v in proj.values()),
    "lines": sum(text[m].count("\n") for m in mod if proj[m] == p),
    "bytes": sum(len(text[m].encode()) for m in mod if proj[m] == p)} for p in ("Leaves","Twist","Contact","Mechanics")}
out["project_import_edges"] = {a + " -> " + b: n for (a, b), n in sorted(collections.Counter(
    (proj[m], proj[x]) for m in mod for x in inner[m]).items())}
out["external_imports"] = {"count": len(external), "all_under_Mathlib": all(x.startswith("Mathlib") for x in external),
    "other": [x for x in external if not x.startswith("Mathlib")]}

# --- trust-relevant tokens, comments and strings removed, audit driver separated
tokens = ["sorry","admit","native_decide","ofReduceBool","reduceBool","trustCompiler","skipKernelTC","implemented_by","csimp","extern",
          "unsafe","opaque","addDecl","run_cmd","run_meta","elab","initialize","axiom","macro","macro_rules","syntax","partial","decide +kernel","by decide"]
scan = {}
for t in tokens:
    pat = re.compile(r"(?<![\w.'])" + re.escape(t) + r"(?![\w'])")
    hits = {m: len(pat.findall(c)) for m, c in code.items() if m != "Audit" and pat.search(c)}
    scan[t] = {"occurrences": sum(hits.values()), "files": len(hits), "examples": sorted(hits)[:12]}
out["source_token_scan"] = scan
out["sourced_options"] = dict(collections.Counter(re.findall(r"set_option +([\w.]+)", "\n".join(code.values()))).most_common())

# --- public index
led = tsv(L / "declarations.tsv.gz")
names = [r["name"] for r in led]
by = {r["name"]: r for r in led}
check("public declarations", len(led), 69183)
check("distinct public names", len(set(names)), 69183)
kinds = collections.Counter(r["kind"] for r in led)
check("public theorems", kinds["theorem"], 48810)
m_of = {k: m for m, k in mod.items()}
decl_mod = {r["name"]: m_of[r["file"]] for r in led}
out["public_kinds"] = dict(kinds)
out["public_by_project"] = {p: {"declarations": sum(proj[decl_mod[n]] == p for n in names),
    "theorems": sum(proj[decl_mod[r["name"]]] == p and r["kind"] == "theorem" for r in led)} for p in out["projects"]}
with_public = set(decl_mod.values())
out["module_coverage"] = {"modules_with_public_declarations": len(with_public),
    "modules_without_public_declarations": len(allm - with_public - {"Audit"})}
out["terminal_coverage"] = {"entry": "MCJoin.Stage056", "modules": len(term), "modules_outside": len(allm - term - {"Audit"}),
    "public_declarations_inside": sum(decl_mod[n] in term for n in names),
    "public_declarations_outside": sum(decl_mod[n] not in term for n in names),
    "public_theorems_outside": sum(decl_mod[r["name"]] not in term and r["kind"] == "theorem" for r in led)}
badline = [r["name"] for r in led if r["name"].split(".")[-1] not in text[decl_mod[r["name"]]].splitlines()[int(r["line"]) - 1]]
check("index source lines that miss the declared name", len(badline), 0)

# --- transcripts: re-parse every message without using the recorded line offsets
AX = re.compile(r"^'([^']+(?:'[^']*)*)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])", re.S)
total = lines = 0; seen, printed, axioms = [], {}, {}
iso = {}
types = {}
groups = collections.defaultdict(list)
for r in led: groups[int(r["part"])].append(r)
zdir = ext / "prints" / "transcripts"
parts = sorted(zdir.glob("*.zst"))
check("transcript groups", len(parts), 315)
exits = collections.Counter()
for p in parts:
    i = int(p.stem)
    meta = json.loads(p.with_suffix(".json").read_text())
    exits[meta["batch"]["exit"]] += 1
    raw = zstandard.ZstdDecompressor().decompress(p.read_bytes(), max_output_size=1 << 31)
    total += len(raw)
    t = raw.decode()
    ls = t.split("\n")
    lines += t.count("\n")
    for m in re.finditer(r"^'(\S+)' (?:does not depend on any axioms|depends on\s+axioms:\s+\[([^\]]*)\])", t, re.M):
        n = m[1]
        if n in axioms: check("duplicate axiom report " + n, 1, 0)
        axioms[n] = frozenset(x.strip() for x in m[2].split(",")) if m[2] else frozenset()
    if re.search(r"\b(sorryAx|declaration uses 'sorry')\b", t): check("sorry marker in group %d" % i, True, False)
    for r in groups[i]:
        a, b = int(r["type_line"]) - 1, int(r["print_line"]) - 1
        ty = "\n".join(ls[a:b]); head = ls[b]
        seen.append(r["name"])
        types[r["name"]] = ty
        printed[r["name"]] = next((w for w in ("theorem","def","abbrev","structure","class","inductive","instance","axiom","opaque","constructor") if re.search(r"(?:^|\s|\])" + w + r"\s", head[:300])), "?")
check("uncompressed transcript bytes", total, 1019947048)
check("transcript lines", lines, 11387501)
check("transcript groups with exit 0", exits[0], 315)
check("theorem axiom reports found by scanning", len(axioms), 48810)
check("axiom-report names equal indexed theorems", set(axioms) == {n for n in names if by[n]["kind"] == "theorem"}, True)
union = set().union(*axioms.values())
check("union of reported axioms", sorted(union), ["Classical.choice", "Quot.sound", "propext"])
check("axiom reports that differ from the index", sum(" ".join(sorted(v)) != by[n]["logical_dependencies"].replace("none", "") for n, v in axioms.items()), 0)
out["axiom_sets_of_public_theorems"] = {(" ".join(sorted(k)) or "none"): v for k, v in collections.Counter(axioms.values()).most_common()}
out["printed_keyword_by_indexed_kind"] = {f"{a} printed as {b}": n for (a, b), n in collections.Counter((by[n]["kind"], printed[n]) for n in names).most_common()}

# --- closure traversal
kcount = collections.Counter(); sums = [0] * 5; roots, rmods = [], {}; axs = []; scal = {}
runtime_axioms = 0
with (ext / "kernel/kernel/closure.tsv.zst").open("rb") as f:
    for raw in io.BufferedReader(zstandard.ZstdDecompressor().stream_reader(f)):
        k, *v = raw.decode().rstrip("\n").split("\t"); kcount[k] += 1
        if k == "module":
            rmods[v[0]] = v[6:]; roots += v[6:]; sums = [a + int(b) for a, b in zip(sums, v[1:6])]
        elif k == "axiom": axs.append(v[0])
        elif k in ("reachable", "total"): scal[k] = int(v[0])
check("closure module rows", kcount["module"], 12500)
check("safe roots listed by name", len(roots), 182654)
check("distinct safe roots", len(set(roots)), 182654)
check("theorem constants among safe roots (receipt sum)", sums[1], 145082)
check("closure logical axioms", sorted(axs), ["Classical.choice", "Quot.sound", "propext"])
check("public names contained in safe roots", len(set(names) - set(roots)), 0)
check("runtime-only axiom rows", kcount["unsafe-only"], 5832)
check("unresolved runtime rows", kcount["runtime-unresolved"], 1486300)
out["closure"] = {"reachable_reported": scal["reachable"], "reachable_names_released": 0,
    "note": "The archive records 247,072 as a scalar. The visited names are absent, so this count and its membership need a fresh traversal.",
    "row_kinds": dict(kcount), "additional_safe_roots": len(set(roots) - set(names))}
rep = {n: c for n, c in collections.Counter(roots).items() if c > 1}
out["closure"]["repeated_root_names"] = {"names": len(rep), "extra_rows": sum(rep.values()) - len(rep), "all_equation_lemmas": all(re.search(r"\.eq_\d+$", n) for n in rep),
    "repeats_within_one_module": sum(len(v) != len(set(v)) for v in rmods.values()), "public_names_repeated": sum(n in by for n in rep)}
# additional safe roots: which are neither private nor compiler generated?
gen = re.compile(r"(^_private\.|\._|\.(eq_\d+|eq_def|proof_\d+|match_\d+|mk|rec|recOn|casesOn|noConfusion|noConfusionType|brecOn|below|binductionOn|ibelow|ndrec|ndrecOn|inj|injEq|sizeOf_spec|ext|ext_iff|splitter|toCtorIdx|ofNat|congr_simp|induct|fun_cases|unfold|elim|ctorIdx|sizeOf_\d+|refl|to[A-Z]\w*)$|_aux|\.match_|sizeOf|\.eq_\d+$)")
structs = {n for n in names if by[n]["kind"] in ("structure", "inductive")}
extra = [n for n in set(roots) - set(names) if not gen.search(n)]
field = [n for n in extra if n.rsplit(".", 1)[0] in structs]
rest = sorted(set(extra) - set(field))
inst = [n for n in rest if re.search(r"(^|\.)inst[A-Z]", n)]
rest = [n for n in rest if n not in set(inst)]
out["additional_roots_breakdown"] = {"private_or_generated_pattern": len(set(roots) - set(names)) - len(extra),
    "structure_fields_or_constructors": len(field), "auto_named_instances": len(inst), "other": len(rest), "other_examples": rest[:60]}
out["other_additional_roots"] = rest

# --- the isotropic implication as a hypothesis, folded and unfolded
out["header_examples_in_public_index"] = [n for n in names if by[n]["file"] == "Mechanics/Audit.lean"]
fold = sorted(n for n, t in types.items() if "Mono.Join.Classification.SmoothIsotropic" in t and by[n]["kind"] == "theorem")
listed = sorted(n for n, t in types.items() if re.search(r"→\s*(Ericksen\.Local\.)?listed c\b|→\s*Ericksen\.Local\.listed", t))
out["isotropic_premise"] = {"public_theorems_naming_SmoothIsotropic": fold, "public_types_with_implication_into_listed": listed}
out["receipts"] = {}
b = tsv(L / "evidence/build.tsv.gz")
ok = {r["module"]: r for r in b if r["exit"] == "0"}
check("modules with a successful build receipt", len(ok), 12499)
check("receipt source hashes equal archived source", sum(sha(lean[mod[m]].read_bytes()) != r["source_sha256"] for m, r in ok.items()), 0)
def cost(s):
    s = [ok[m] for m in s if m in ok]
    return {"modules": len(s), "cpu_hours_recorded": round(sum(float(r["seconds"]) for r in s) / 3600, 2), "object_bytes": sum(int(r["bytes"]) for r in s), "largest_rss_kib": max(int(r["maxrss_kb"]) for r in s)}
out["receipts"] = {"attempts": len(b), "failed_attempts": collections.Counter(r["exit"] for r in b if r["exit"] != "0"),
    "first_start_utc": datetime.datetime.fromtimestamp(min(int(r["start_unix"]) for r in b), datetime.timezone.utc).isoformat(),
    "last_start_utc": datetime.datetime.fromtimestamp(max(int(r["start_unix"]) for r in b), datetime.timezone.utc).isoformat(),
    "all_modules": cost(allm), "terminal_closure": cost(term)}
check("total successful object bytes", out["receipts"]["all_modules"]["object_bytes"], 12411333072)
entry = {"MCJoin.FortyFour": "Theorem 11.2", "MCJoin.Prescribed": "Theorem 13.1, prescribed placement", "MCJoin.ObservedTable": "Table 8 with overlaps",
    "MCJoin.CommonBall": "Lemma 24.1", "MCJoin.RavelPhysical": "Theorem 32.1", "MCJoin.FrameConclusion": "Theorem 28.1", "MCJoin.RavelClassification": "Theorems 13.1 and 14.1, section 37",
    "MCJoin.FixedNeighborhood": "Theorem 14.1 on all subballs"}
out["entry_point_import_cones"] = {k: {"covers": v, **cost(closure(k))} for k, v in entry.items()}
out["checks"] = checks
out["mismatches"] = [c for c in checks if not c["agree"]]
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(checks), "comparisons,", len(out["mismatches"]), "mismatches")
for c in out["mismatches"]: print("MISMATCH", c)
sys.exit(1 if out["mismatches"] else 0)
