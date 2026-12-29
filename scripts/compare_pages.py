"""Compare the reference PDF with the raw typesetting and the complete release."""
from pathlib import Path
import hashlib
import sys
import fitz
from release_pdf import expected_digest
SHA256 = expected_digest()

if not __debug__:
    raise SystemExit("Enable assertions.")
if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/compare_pages.py /path/to/reference.pdf")
root = Path(__file__).resolve().parents[1]
reference = Path(sys.argv[1])
release = root / "release/Monoclinic.pdf"
raw = root / "build/Monoclinic-pdflatex.pdf"
assert hashlib.sha256(reference.read_bytes()).hexdigest() == SHA256, "Unexpected reference PDF"
assert raw.is_file(), "Run make exact to generate the raw PDF first."
with fitz.open(reference) as a, fitz.open(raw) as b:
    assert len(a) == len(b) == 350
    assert a.get_page_labels() == b.get_page_labels()
    assert a.get_toc() == b.get_toc()
    assert a.resolve_names() == b.resolve_names()
    links = 0
    for i, (p, q) in enumerate(zip(a, b), 1):
        assert p.get_label() == q.get_label() and p.rect == q.rect, ("page", i)
        assert p.get_text() == q.get_text(), ("text", i)
        assert p.read_contents() == q.read_contents(), ("content stream", i)
        assert p.get_links() == q.get_links(), ("links", i)
        links += len(p.get_links())
        for dpi in (72, 144):
            assert p.get_pixmap(dpi=dpi).samples == q.get_pixmap(dpi=dpi).samples, ("render", i, dpi)
    print(len(a), "raw pdfLaTeX pages match the reference in text, size, labels, content streams and RGB pixels at 72 and 144 dpi.")
    print(len(a.get_toc()), "outline entries,", len(a.resolve_names()), "named destinations and", links, "links agree.")
assert release.read_bytes() == reference.read_bytes(), "Release differs from the reference"
print("Release matches every byte of the revised PDF. SHA-256", SHA256)
