"""Guard against stale point-by-point maps after a manuscript change."""
from pathlib import Path
import hashlib, csv, re, fitz
R = Path(__file__).resolve().parents[1]
if not __debug__:
    raise SystemExit("Enable assertions.")
def read(p):
    with (R/p).open(encoding="utf-8") as f:
        return list(csv.DictReader(f,delimiter="\t"))
keys = {t["stable TeX key"]:t for t in read("docs/registers/current_statements.tsv")}
cross = read("supplements/edition-map.tsv")
assert len(cross)==len(keys)==689
for t in cross:
    s=keys[t["key"]]
    assert (s["address"],s["line"],s["page"],s["source"])==(t["address"],t["current_line"],t["current_page"],t["source"])
blocks = {r["key"]:r for r in read("supplements/statement-diff.tsv")}
seen=set()
for folder in ["sections","appendices"]:
    for p in (R/"paper"/folder).glob("*.tex"):
        for m in re.finditer(r"\\begin\{(theorem|lemma|proposition|corollary)\}.*?\\end\{\1\}",p.read_text(),re.S):
            key=re.search(r"\\label\{([^}]+)\}",m[0])[1]
            assert key not in seen
            seen.add(key)
            r=blocks[key]
            assert r["source"]==p.relative_to(R).as_posix() and r["address"]==keys[key]["address"]
            assert hashlib.sha256(m[0].encode()).hexdigest()==r["new_sha256"]
            old=m[0].replace(r" satisfying the three force conditions of Theorem~\ref{rigid}","") if key=="dimension" else m[0]
            assert hashlib.sha256(old.encode()).hexdigest()==r["old_sha256"]
assert len(blocks)==35 and set(blocks)==seen
types=(R/"lean/THEOREMS.md").read_text()
comparisons=read("paper-lean-map.tsv")
names={d["name"] for d in comparisons}
assert len(comparisons)==50 and len(names)==48
assert names|{d["name"] for d in read("lean/selected.tsv")}==set(re.findall(r"^### `([^`]+)`$",types,re.M))
for volume,offset,count in [("I",0,8),("II",8,5)]:
    doc=fitz.open(R/f"supplements/Volume-{volume}.pdf")
    text=(R/f"supplements/Volume-{volume}.md").read_text()
    assert len(doc)==count
    for r in comparisons:
        if r["guide_volume"]!=volume:
            continue
        page=doc[int(r["guide_page"])-offset-1].get_text()
        for k in ["name","lean_source","topic"]:
            assert r[k] in page and r[k] in text,(r[k],volume)
        for k in ["paper_argument","formal_route","next_use"]:
            assert r[k] in text
print("Verified 689 current addresses, 35 statement blocks and 50 comparisons in both PDF and Markdown.")
