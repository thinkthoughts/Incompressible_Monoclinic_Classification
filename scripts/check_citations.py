"""Check citation keys, locations and PDF destinations without contacting external sites."""
from pathlib import Path
from collections import Counter
import csv, re, fitz

if not __debug__:
    raise SystemExit("Enable assertions.")
root=Path(__file__).resolve().parents[1]
paper=root/"paper"
bib=re.findall(r"^\\bibitem\{([^}]+)\} (.*)$",(paper/"references.tex").read_text(),re.M)
def entries(path):
    with (root/path).open(encoding="utf-8") as f:
        return list(csv.DictReader(f,delimiter="\t"))
prior=entries("docs/registers/citation_evidence.tsv")
review=entries("supplements/references.tsv")
keys=[k for k,t in bib]
assert keys==[r["key"] for r in review]==[r["bibkey"] for r in prior]
assert len(set(keys))==len(keys)==67
counts=Counter(k for p in paper.rglob("*.tex")
               for item in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}",p.read_text())
               for k in item.split(","))
assert set(counts)==set(keys)
doc=fitz.open(root/"release/Monoclinic.pdf")
names=doc.resolve_names()
assert {x for x in names if x.startswith("cite.")}=={"cite."+k for k in keys}
places={k:[] for k in keys}
urls=set()
refpages={names["cite."+k]["page"] for k in keys}
for p in doc:
    for l in p.get_links():
        dest=l.get("nameddest","")
        if dest.startswith("cite."):
            assert names[dest]["page"]==l["page"] and l["page"] in refpages
            places[dest[5:]].append(p.get_label())
        if p.number in refpages and "uri" in l:
            urls.add(l["uri"])
expected=set()
for i,(k,entry) in enumerate(bib):
    r=review[i]
    assert str(i+1)==r["number"] and entry==prior[i]["bibliography entry (TeX)"]
    links=re.findall(r"\\(?:href|url)\{([^}]+)\}",entry)
    assert r["reference_targets"].split()==links
    assert r["comparison_sources"].startswith("https://")
    expected.update(links)
    assert counts[k]==len(places[k])==int(r["links_in_pdf"])
    assert r["printed_citation_pages"]==", ".join(dict.fromkeys(places[k]))
    dest=names["cite."+k]
    page=doc[dest["page"]]
    pos=page.rect.height-dest["to"][1]
    assert any(w[4]==f"[{i+1}]" and abs(w[1]-pos)<18 for w in page.get_text("words")),k
assert expected==urls,(expected-urls,urls-expected)
print(f"{len(keys)} distinct references, {sum(counts.values())} citation links and {len(urls)} unique bibliography URIs agree with the manuscript source and review tables.")
