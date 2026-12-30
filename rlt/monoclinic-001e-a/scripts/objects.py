#!/usr/bin/env python3
"""Compare freshly built .olean files with the object digests in the archived build receipts.

usage: objects.py CHECKOUT OUT.json
"""
import csv, gzip, hashlib, io, json, sys
from pathlib import Path
src, dest = Path(sys.argv[1]), Path(sys.argv[2])
rec = {r["module"]: r for r in csv.DictReader(io.StringIO(gzip.decompress((src/"lean/evidence/build.tsv.gz").read_bytes()).decode()), delimiter="\t") if r["exit"] == "0"}
rows = []
for p in ("Leaves", "Twist", "Contact", "Mechanics"):
    lib = src/"build/lean056"/p/".lake/build/lib/lean"
    for f in sorted(lib.rglob("*.olean")):
        m = ".".join(f.relative_to(lib).with_suffix("").parts); b = f.read_bytes()
        rows.append({"module": m, "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b), "same_as_receipt": hashlib.sha256(b).hexdigest() == rec[m]["object_sha256"] and len(b) == int(rec[m]["bytes"])})
o = {"fresh_objects": len(rows), "identical_to_receipts": sum(r["same_as_receipt"] for r in rows), "different": [r["module"] for r in rows if not r["same_as_receipt"]], "objects": rows}
dest.write_text(json.dumps(o, indent=1) + "\n"); print({k: v for k, v in o.items() if k != "objects"}); sys.exit(0 if rows and o["fresh_objects"] == o["identical_to_receipts"] else 1)
