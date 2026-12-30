#!/usr/bin/env python3
"""Inventory explicit external-looking premises in the types of public theorems.

usage: hypotheses.py CHECKOUT EXTRACTED OUT.json
Works on the archived #check output. This is a text classification of displayed types,
so it locates premises by the names and shapes listed below and claims no completeness
for arbitrary mathematical assumptions.
"""
import collections, csv, gzip, io, json, re, sys
from pathlib import Path
import zstandard
src, ext, dest = map(Path, sys.argv[1:4])
led = list(csv.DictReader(io.StringIO(gzip.decompress((src/"lean/declarations.tsv.gz").read_bytes()).decode()), delimiter="\t"))
g = collections.defaultdict(list)
for r in led: g[int(r["part"])].append(r)
T = {}
for i, rows in g.items():
    ls = zstandard.ZstdDecompressor().decompress((ext/f"prints/transcripts/{i:03}.zst").read_bytes(), max_output_size=1<<31).decode().split("\n")
    for r in rows: T[r["name"]] = "\n".join(ls[int(r["type_line"])-1:int(r["print_line"])-1])
K = {r["name"]: r for r in led}
thm = [n for n in T if K[n]["kind"] == "theorem"]
def split(t):
    """conclusion = text after the last top-level ' : ' separator of the signature"""
    d = 0; i = t.find(" ") if " " in t else 0
    for j, c in enumerate(t):
        if c in "([{⟨": d += 1
        elif c in ")]}⟩": d -= 1
        elif c == ":" and d == 0 and t[j+1:j+2] in (" ", "\n") : return t[:j], t[j+1:]
    return t, ""
flat = lambda s: " ".join(s.split())
A = r"(∀ \(c : Ericksen\.Local\.Chart\)"
out = {}
fold = [n for n in thm if "Classification.SmoothIsotropic" in split(T[n])[0]]
prem = []
for n in thm:
    h, c = split(T[n])
    if re.search(r"Ericksen\.Local\.listed c\)", flat(h)) and n not in fold:
        f = flat(h)
        smooth_two_trace = bool(re.search(r"ContDiffOn ℝ \(?↑?⊤?∞?\)? ?W Ω", f)) or "ContDiffOn ℝ (↑⊤) W Ω" in f
        prem.append({"name": n, "file": K[n]["file"] + ":" + K[n]["line"],
            "shape": "smooth two-trace implication, unfolded" if smooth_two_trace else "narrower or older isotropic input"})
out["isotropic"] = {"named": sorted(fold), "unfolded": sorted(prem, key=lambda r: r["name"]),
    "unfolded_by_shape": dict(collections.Counter(p["shape"] for p in prem))}
named = {}
for k in ("Ericksen.Variable.analyticConstraintInterior", "Ericksen.Variable.orderedSpectralDimensionBound", "analyticConstraintInterior", "orderedSpectralDimensionBound"):
    named[k] = sorted(n for n in thm if re.search(r":\s*" + re.escape(k) + r"\)", split(T[n])[0]))
out["other_named_inputs"] = named
sel = ["Mono.Join.fortyfour","Mono.Join.finite","Mono.Join.prescribed_iff","Mono.Join.prescribed_tangents_iff",
 *["Mono.Join.Classification."+x for x in "nonrigid_necessary nonrigid_converse nonrigid atlas_converse local_atlas atlas_fixed_ball fixed_ball_atlas atlas_on_subballs subballs_atlas body_necessary body_converse body_atlas experiments all_particles compatibility euclidean euclidean_necessary euclidean_converse frame_theorem calibrated_angles rigid_criterion rigid_pressure".split()],
 "Mono.Join.PressureSpin.Ravel.component","Mono.Join.PressureSpin.Ravel.twist","Mono.Join.PressureSpin.Ravel.five_column_rank","Mono.Join.motion_pair","Mono.Join.pair_exclusion"]
out["terminal"] = {}
for n in sel:
    h, c = split(T[n]); r = K[n]
    out["terminal"][n] = {"source": r["file"]+":"+r["line"], "part": int(r["part"]), "type_line": int(r["type_line"]),
      "isotropic_premise_in_type": "SmoothIsotropic" in T[n] or "Ericksen.Local.listed" in T[n],
      "logical_axioms": r["logical_dependencies"], "type": T[n].strip()}
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False)+"\n")
print(len(fold), "theorems name SmoothIsotropic;", len(prem), "carry a premise ending in 'listed c'", out["isotropic"]["unfolded_by_shape"], {k: len(v) for k, v in named.items()})
