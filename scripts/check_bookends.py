"""Manuscript author texts and PDF links. Run this check with assertions enabled."""
import fitz,hashlib,re
from pathlib import Path
from folios import Folios
if not __debug__:raise SystemExit('Enable assertions.')
r=Path(__file__).resolve().parents[1]
doc=fitz.open(r/'release/Monoclinic.pdf')
f=Folios(doc)
assert f.labels==[str(i) for i in range(1,6)]+['i','ii','iii','iv']+[str(i) for i in range(6,347)]
for p in doc:assert p.get_text().strip().splitlines()[-1]==p.get_label()
print('350 PDF pages. Printed numbers and PDF labels agree on 1–5, i–iv, 6–346.')
pre='Preface from the Human Author'
end='Concluding Remarks from the Human Author'
out=doc.get_toc(simple=False)
assert [t for _,t,_,_ in out[:3]]==['Contents',pre,'1 Introduction']
assert [t for _,t,_,_ in out[-2:]]==[end,'References']
for label,place,first in [(pre,2,'i'),('1 Introduction',2,6),(end,5,340),('References',5,343)]:
 row,=[x for x in out if x[1]==label]
 assert row[2]==1+f.index(first)
 q=doc[f.index(place)]
 assert row[3]['nameddest'] in [l.get('nameddest') for l in q.get_links() if l.get('page')==f.index(first)]
 if label in (pre,end,'References'):
  assert label+'\n'+str(first)+'\n' in q.get_text()
for numbers,title in [(['i','ii','iii','iv'],pre),([338,339],'Appendix L / Verification and provenance'),([340,341,342],end),([343,344,345,346],'References')]:
 for number in numbers:
  assert doc[f.index(number)].get_text().startswith(title+'\n'),number
print('Running titles checked on all author pages and references.')
for name,digest in [
 ('preface.tex','c44cf1dce8aa6a149fbc503aa7f9a2bc7a1ad48484b03a628187d46140714785'),
 ('concluding-remarks.tex','2d559ccb7f7ec1e7fc75d99ada698af6d92711adfef10d1a7eaa8d4582e1c61c'),
 ('monoclinic_geometry.tex','810a142821f3e0d5fc43b98f6c5a2f4ce9d0dcf70995617f0af1b76d1e8dbe15'),
]:
 raw=(r/'paper'/name).read_bytes()
 if name=='preface.tex':
  # Undo the two revised sentence openings, the first-paragraph addition and
  # the paragraph joins before checking the author's original source digest.
  for revised, original in [
   (b'In this setting, the notion of similarity of interest to us', b'The notion of similarity of interest to us'),
   (b'As you can imagine, the enormity of the Lean development', b'Of course, the enormity of the Lean development'),
  ]:
   assert raw.count(revised) == 1
   raw = raw.replace(revised, original)
  anchor = b"that of universal deformations of anisotropic elastic solids."
  addition = b"  In this setting, we seek placement-material layout pairs for which every elastic strain energy in a given class admits a pressure field whose gradient balances the elastic force per unit current volume."
  assert raw.count(anchor + addition + b"\n\n") == 1
  raw = raw.replace(anchor + addition, anchor)
  assert raw.count(br'geometry:  \emph{Which two nonparallel')==1
  assert raw.count(b'curl-free?}  What a lovely mathematical question.')==1
  raw=raw.replace(br'geometry:  \emph{Which two nonparallel',b'geometry:\n\n'+br'\emph{Which two nonparallel')
  raw=raw.replace(b'curl-free?}  What a lovely mathematical question.',b'curl-free?}\n\nWhat a lovely mathematical question.')
 assert hashlib.sha256(raw).hexdigest()==digest
 print(name, 'matches the supplied source after accounting for two paragraph joins, the added sentence on placement-material layout pairs and two revised sentence openings.' if name=='preface.tex' else 'matches the supplied 27 December source.')
opening=(r/'paper/sections/01_opening.tex').read_text()
assert opening.count(r'We fix both the placement and the layout. We call such a placement-material layout pair \emph{universal} if, for every law in the monoclinic class, the elastic force per unit current volume is equal to the gradient of a pressure on a small ball. We seek a local pressure. Extending it around a hole in the body can impose a further restriction.')==1
print('The definition names the placement-material layout pair and retains the local pressure qualification.')
isotropic='https://github.com/johndtuesday/Ericksen_Classification'
iso=doc[f.index(343)]
assert any(x.get('uri')==isotropic for x in iso.get_links())
print('Reference 14 links to the isotropic paper repository.')
assert any(x['page']==f.index(111) and x.get('nameddest')=='figure.272'
           for n in range(340,343) for x in doc[f.index(n)].get_links())
assert 'Figure 69' in doc[f.index(111)].get_text()
a=doc[f.index(341)]
assert 'Return to Euclidean geometry' in a.get_text()
assert 'Geometric rigidity and classification' in a.get_text()
assert len(a.get_drawings())>10 and not a.get_images()
log=r/'build/Monoclinic.log'
if not log.exists():log=r/'docs/build/Monoclinic.log'
log=log.read_text(errors='replace')
assert re.findall('AUTHORFLOAT (.+)',log)==['top closing-geometry 341']
h,dep=map(int,re.findall(r'AUTHORBOX closing-geometry (\d+) (\d+)',log)[0])
assert 525<(h+dep)*72/(65536*72.27)<550
print('Unnumbered closing diagram on p. 341 and reference to Figure 69 on p. 111 checked.')

# Match the article, citation text and reading copy to the PDF title.
title = doc.metadata['title']
assert title and ' '.join(doc[0].get_text().split('John A. Evans',1)[0].split()) == title
assert (r/'README.md').read_text().splitlines()[0] == '# ' + title
assert (r/'CITATION.cff').read_text().count('title: "'+title+'"') == 2
assert title in (r/'LICENSE.md').read_text()
with fitz.open(r/'research/Monoclinic_44_Laws.pdf') as reading:
    assert title in ' '.join(reading[0].get_text().split())
print('The standalone title agrees across both PDFs, README, citation and license attribution.')
