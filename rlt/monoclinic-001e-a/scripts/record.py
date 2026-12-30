#!/usr/bin/env python3
"""Run one command as the current user and store its log and receipt.

usage: record.py OUTDIR LABEL CWD [--timeout S] -- COMMAND...
Writes OUTDIR/logs/LABEL.txt and OUTDIR/runs/LABEL.json. Refuses to run as root.
A receipt records what happened; it assigns no PASS or FAIL.
"""
import datetime, hashlib, json, os, platform, resource, subprocess, sys, time
from pathlib import Path

if os.geteuid() == 0:
    sys.exit("record.py runs audited code and must be started as a non-root user.")
i = sys.argv.index("--")
head, cmd = sys.argv[1:i], sys.argv[i + 1:]
out, label, cwd = Path(head[0]), head[1], head[2]
limit = float(head[head.index("--timeout") + 1]) if "--timeout" in head else None
for d in ("logs", "runs"):
    (out / d).mkdir(parents=True, exist_ok=True)
log = out / "logs" / (label + ".txt")
start = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
t = time.monotonic()
timed_out = False
with log.open("wb") as f:
    p = subprocess.Popen(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        code = p.wait(limit)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(p.pid, 9)
        code = p.wait()
sec = round(time.monotonic() - t, 2)
r = {
    "label": label, "command": cmd, "cwd": cwd, "started_utc": start,
    "seconds": sec, "exit": code, "timed_out": timed_out,
    "max_child_rss_kib": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
    "uid": os.geteuid(), "machine": platform.machine(),
    "log": "logs/" + label + ".txt", "log_bytes": log.stat().st_size,
    "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
}
(out / "runs" / (label + ".json")).write_text(json.dumps(r, indent=1) + "\n")
print(label, "exit", code, "in", sec, "s", "TIMEOUT" if timed_out else "")
sys.exit(code if 0 <= code < 256 else 1)
