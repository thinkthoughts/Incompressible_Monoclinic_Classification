"""Reproduce the current release using the typeset PDF and a stable trailer ID."""
import hashlib
import re
from pathlib import Path


def expected_digest():
    manifest = Path(__file__).resolve().parents[1] / "SHA256SUMS"
    value, = [r.split("  ", 1)[0] for r in manifest.read_text().splitlines()
              if r.endswith("  release/Monoclinic.pdf")]
    return value


def release_bytes(raw_pdf):
    """Make the two equal pdfTeX trailer IDs independent of the build path."""
    data = raw_pdf.read_bytes()
    start = int(data.rsplit(b"startxref", 1)[1].split()[0])
    end = data.index(b"stream", start)
    match = re.compile(rb"/ID \[<([0-9A-Fa-f]{32})> <(\1)>\]").search(data, start, end)
    if match is None:
        raise ValueError("Unrecognized pdfTeX trailer")
    body = data[:match.start()] + data[match.end():]
    value = hashlib.sha256(body).hexdigest()[:32].upper().encode("ascii")
    result = data[:match.start()] + b"/ID [<" + value + b"> <" + value + b">]" + data[match.end():]
    assert len(result) == len(data)
    return result
