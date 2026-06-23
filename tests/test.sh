#!/usr/bin/env bash
set -uo pipefail

python3 /tests/test_output.py
status=$?

mkdir -p /logs/verifier

if [ ! -f /logs/verifier/reward.txt ]; then
  printf '0\n' > /logs/verifier/reward.txt
fi

if [ ! -f /logs/verifier/ctrf.json ]; then
  cat > /logs/verifier/ctrf.json <<'JSON'
{
  "results": {
    "tool": {
      "name": "custom-python-verifier"
    },
    "summary": {
      "tests": 0,
      "passed": 0,
      "failed": 1,
      "skipped": 0
    },
    "tests": [
      {
        "name": "verifier_runtime",
        "status": "failed",
        "message": "Verifier exited before writing CTRF output."
      }
    ]
  }
}
JSON
fi

exit "$status"
