"""Verify the public release offline. No tactic or Lean process runs here."""
import argparse, csv, gzip, hashlib, io, json, re, sys, collections
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    sys.exit("Enable Python assertions.")
L = Path(__file__).resolve().parent
R, E = L.parent, L / "evidence"
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
def sha(b):
    return hashlib.sha256(b).hexdigest()
def read(p):
    return gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()
def table(p):
    return csv.DictReader(io.StringIO(read(p).decode()), delimiter="\t")
def digests(p):
    lines = p.read_text().splitlines()
    d = {l[66:]:l[:64] for l in lines}
    assert len(lines) == len(d) and all(re.fullmatch('[a-f0-9]{64}  .+', l) for l in lines)
    return d
def asset(part):
    name = "Monoclinic-" + part + "-056.zip"
    file = args.assets / name
    if not file.is_file():
        raise SystemExit(f"Missing {file}. See RUN.md for the three archives in assets/.")
    with file.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == digests(L / "ASSETS.sha256")[name], name
    return ZipFile(file)
def index():
    global ledger, records, graph, imports, replay, paper
    paper = {r["stable TeX key"]:r for r in table(R / "docs/registers/current_statements.tsv")}
    ledger = {r["name"]:r for r in table(L / "declarations.tsv.gz")}
    records = list(table(E / "ordered.tsv.gz"))
    graph = json.loads(read(E / "graph.json.gz"))
    imports = graph["imports"]
    replay = json.loads(read(E / "replay.json"))
    signatures = json.loads(read(E / "replay-inputs.json"))
    assert sha(read(E / "replay-inputs.json")) == replay["inputs"]
    assert sha(read(E / "ordered.tsv.gz")) == replay["index_sha256"]
    assert sha(read(E / "graph.json.gz")) == signatures["graph.json"]
    assert sha(read(L / "Inputs.sha256")) == signatures["Inputs.sha256"]
    assert digests(L / "Inputs.sha256") == graph["inputs"] and len(graph["inputs"]) == 12512
    assert len(paper) == 689 and len(ledger) == len(records) == replay["names"] == 69183
    assert len(imports) == 12500 and imports.keys() == graph["info"].keys()
    assert [r["name"] for r in records] == list(ledger)
    assert set(int(r["part"]) for r in records) == set(range(1,316))
    for r in records:
        d = ledger[r["name"]]
        p = paper[d["registration"]]
        assert (p["address"],p["page"]) == (d["address"],d["printed_page"])
        assert (d["kind"] == "theorem") == (r["axiom_line"] != "-")
        assert r["type_changed"] == r["print_changed"] == "0"
        assert d["axioms_line"] == r["axiom_line"]
        assert all(d[k] == r[k] for k in ("part","type_line","print_line","logical_dependencies"))
        assert set(d["logical_dependencies"].split()) <= AXIOMS | {"none","-"}
        assert d["file"] in graph["inputs"]
    assert sum(r["kind"] == "theorem" for r in ledger.values()) == replay["axioms"] == 48810
    done, failed = set(),set()
    for t in table(E / "build.tsv.gz"):
        n = t["module"]
        assert n not in done and set(imports[n]) <= done
        assert graph["info"][n][:2] == [t["file"],t["source_sha256"]]
        (done if t["exit"] == "0" else failed).add(n)
    assert failed <= done and done == imports.keys() - {"Audit"}
    used, todo = set(), ["Audit"]
    while todo:
        n = todo.pop()
        if n not in used:
            todo.extend(imports[n])
            used.add(n)
    assert used == imports.keys()
    for file,count in [(R/"paper-lean-map.tsv",50),(L/"selected.tsv",56)]:
        items = list(table(file))
        assert len(items) == count
        for t in items:
            d = ledger[t["name"]]
            if "interface" in t:
                assert t["lean_source"] == d["file"] + ":" + d["line"]
                p = paper[t["paper_key"]]
                assert (t["printed_page"],t["paper_line"],t["paper_file"]) == (p["page"],p["line"],"paper/"+p["source"])
            else:
                assert [t["source"],t["line"],t["kind"]] == [d["file"],d["line"],d["kind"]]
    print("Indexed 69,183 declarations, 48,810 theorems, 50 interfaces and 56 selected entries. Build receipts cover 12,499 imported modules.")
def source():
    global header
    with asset("Lean") as z:
        files = graph["inputs"]
        assert len(z.namelist()) == len(files) and set(z.namelist()) == files.keys()
        names = collections.defaultdict(list)
        for r in ledger.values():
            names[r["file"]].append((int(r["line"]),r["name"]))
        for p,h in files.items():
            assert p.split('/')[0] in {"Twist","Mechanics","Leaves","Contact"}
            assert ".." not in Path(p).parts and "\\" not in p
            b = z.read(p)
            assert sha(b) == h, p
            if not p.endswith(".lean"):
                continue
            mod = ".".join(Path(p).with_suffix("").parts[1:])
            assert graph["info"][mod][:2] == [p,h]
            text = b.decode()
            assert sorted(set(re.findall(r"^import\s+([.\w]+)",text,re.M)) & imports.keys()) == imports[mod]
            if names[p]:
                lines = text.splitlines()
                for line,n in names[p]:
                    assert 1 <= line <= len(lines) and n.split(".")[-1] in lines[line-1], (n,p,line)
            if mod == "Audit":
                raw = text
        sections = raw.split("#check ")
        header = sections.pop(0)
        assert [x.splitlines()[0] for x in sections] == list(ledger)
        assert re.findall(r"^#print ([^\s]+)$",raw,re.M) == list(ledger)
        assert re.findall(r"^#print axioms (.+)$",raw,re.M) == [n for n,r in ledger.items() if r["kind"]=="theorem"]
        from partition import parts
        for p,group in zip(table(E/"partitions.tsv"),parts(raw),strict=True):
            assert sha(group.encode()) == p["sha256"]
        if args.extract:
            out = R / "build/lean056"
            if out.exists():
                if any((out/p).is_symlink() or not (out/p).is_file() or sha((out/p).read_bytes())!=h for p,h in files.items()):
                    sys.exit("Existing checkout differs. Move build/lean056 aside to preserve local edits.")
            else:
                out.mkdir(parents=True)
                z.extractall(out)
                assert all(sha((out/p).read_bytes())==h for p,h in files.items())
            assert not [p for p in out.rglob("*.lean") if ".lake" not in p.parts and p.relative_to(out).as_posix() not in files]
    print("All 12,512 source and configuration files, imports and 315 driver partitions match.")
def prints():
    import zstandard as zs
    groups = collections.defaultdict(list)
    for r in records:
        groups[int(r["part"])].append(r)
    parts = list(table(E/"partitions.tsv"))
    full = hashlib.sha256()
    nbytes = nlines = 0
    with asset("Prints") as z:
        assert len(z.namelist()) == 630
        for i,part in enumerate(parts,1):
            fn = f"transcripts/{i:03}."
            b = z.read(fn+"zst")
            m = json.loads(z.read(fn+"json"))
            assert m["part"] == i and m["compressed_sha256"] == sha(b)
            assert m["batch"]["exit"] == m["type_drift"] == m["print_drift"] == 0
            assert m["query"] == part["sha256"] and m["signature"] == replay["inputs"]
            raw = zs.ZstdDecompressor().decompress(b)
            assert sha(raw) == m["sha256"] and len(raw) == m["size"]
            if i == 1:
                ex = json.loads(read(E/"examples.json"))
                eg = read(E/"examples.log")
                assert ex["exit"]==0 and ex["examples_sha256"]==sha(eg)
                assert sha(eg+raw)==ex["output_sha256"] and eg.count(b"does not depend on any axioms")==2
            full.update(raw)
            nbytes += len(raw)
            lines = raw.splitlines(keepends=True)
            nlines += len(lines)
            assert len(lines) == m["lines"]
            rows = groups[i]
            assert len(rows) == int(part["declarations"]) == m["declarations"]
            assert rows[0]["type_line"]=="1"
            for j,r in enumerate(rows):
                x = int(r["type_line"])-1
                y = int(r["print_line"])-1
                stop = int(rows[j+1]["type_line"])-1 if j+1<len(rows) else len(lines)
                a = stop if r["axiom_line"]=="-" else int(r["axiom_line"])-1
                assert x < y < a <= stop and sha(b"".join(lines[x:y])) == r["type_sha256"]
                assert sha(b"".join(lines[y:a])) == r["print_sha256"]
                if a != stop:
                    msg = " ".join(b"".join(lines[a:stop]).decode().split())
                    prefix = "'"+r["name"]+"' "
                    assert msg.startswith(prefix)
                    tail = msg[len(prefix):]
                    if tail == "does not depend on any axioms":
                        deps = "none"
                    else:
                        deps = " ".join(sorted(re.fullmatch(r"depends on axioms: \[([^\]]+)\]",tail)[1].split(", ")))
                    assert deps == r["logical_dependencies"]
            del lines, raw
    assert nbytes == replay["bytes"] and nlines == replay["lines"] and full.hexdigest() == replay["transcript_sha256"]
    print(f"All 315 transcripts verified, including {nbytes:,} uncompressed bytes, type and print hashes and every theorem axiom report.")
def kernel():
    import zstandard as zs
    counts = [0]*5
    modules, allowed, totals = set(),set(),{}
    public = collections.defaultdict(set)
    for n,d in ledger.items():
        public[".".join(Path(d["file"]).with_suffix("").parts[1:])].add(n)
    with asset("Kernel") as z:
        receipt = json.loads(z.read("kernel/kernel.json"))
        assert receipt == json.loads(read(E/"kernel.json"))
        assert receipt["receipt"] == json.loads(z.read("kernel/exit.json"))
        assert receipt["receipt"]["exit"] == 0 and sha(header.encode()+read(E/"Closure.lean.inc")) == receipt["receipt"]["driver"]
        h = hashlib.sha256()
        with z.open("kernel/closure.tsv.zst") as f, zs.ZstdDecompressor().stream_reader(f) as stream:
            for raw in io.BufferedReader(stream):
                h.update(raw)
                if raw.startswith((b"runtime",b"unsafe-only",b"name-flags")):
                    continue
                kind,*v = raw.decode().rstrip("\n").split("\t")
                if kind=="module":
                    n = v[0]
                    assert n not in modules and public[n] <= set(v[6:]) and int(v[1]) == len(v)-6
                    modules.add(n)
                    counts = [u+int(t) for u,t in zip(counts,v[1:6])]
                elif kind=="axiom":
                    allowed.add(v[0])
                elif kind in {"reachable","total"}:
                    totals[kind] = int(v[0])
                else:
                    raise ValueError(kind)
        assert h.hexdigest() == receipt["sha256"] == receipt["receipt"]["sha256"]
        assert modules==imports.keys() and allowed == AXIOMS and counts == receipt["project_counts"] and totals==receipt["totals"]
    print("Closure evidence matches for 182,654 safe roots and 247,072 reachable constants. Runtime details are recorded separately.")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--assets",type=Path,default=R/"assets")
    for flag in ("source","extract","evidence"):
        ap.add_argument("--"+flag,action="store_true")
    args = ap.parse_args()
    index()
    if args.source or args.extract or args.evidence:
        source()
    if args.evidence:
        prints()
        kernel()
