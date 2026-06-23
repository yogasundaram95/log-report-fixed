#!/usr/bin/env bash
set -euo pipefail

python3 - <<'PY'
import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
report_path = Path("/app/report.json")

total_requests = 0
status_counts = Counter()
ips = set()
path_counts = Counter()

pattern = re.compile(r'^(\S+)\s+\S+\s+\S+\s+\[[^\]]+\]\s+"[^"]*?\s+(\S+)\s+[^"]*"\s+(\d{3})\b')

for line in log_path.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue

    match = pattern.match(line)
    if match is None:
        raise ValueError(f"could not parse log line: {line}")

    ip, path, status = match.groups()
    total_requests += 1
    ips.add(ip)
    status_counts[status] += 1
    path_counts[path] += 1

top_paths = [
    {"path": path, "count": count}
    for path, count in sorted(path_counts.items(), key=lambda item: (-item[1], item[0]))[:3]
]

report = {
    "total_requests": total_requests,
    "status_counts": dict(sorted(status_counts.items())),
    "unique_ips": len(ips),
    "top_paths": top_paths,
}

report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
PY
