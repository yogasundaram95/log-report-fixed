#!/usr/bin/env python3

import json
import sys
import traceback
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
REWARD_PATH = Path("/logs/verifier/reward.txt")
CTRF_PATH = Path("/logs/verifier/ctrf.json")


EXPECTED_REPORT = {
    "total_requests": 12,
    "status_counts": {
        "200": 7,
        "301": 1,
        "404": 2,
        "500": 2,
    },
    "unique_ips": 6,
    "top_paths": [
        {"path": "/api/items", "count": 4},
        {"path": "/", "count": 3},
        {"path": "/login", "count": 2},
    ],
}


def load_report():
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_success_criterion_1_valid_json_object():
    # Verifies success criterion 1: Create /app/report.json as a valid JSON object.
    assert REPORT_PATH.exists(), "/app/report.json does not exist"
    report = load_report()
    assert isinstance(report, dict), "/app/report.json must contain a JSON object"


def test_success_criterion_2_exact_top_level_keys():
    # Verifies success criterion 2: The JSON object must contain exactly total_requests, status_counts, unique_ips, and top_paths.
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "status_counts",
        "unique_ips",
        "top_paths",
    }, "report.json has missing or extra top-level keys"


def test_success_criterion_3_exact_summary_counts():
    # Verifies success criterion 3: total_requests, status_counts, and unique_ips must exactly match the required values.
    report = load_report()
    assert report["total_requests"] == EXPECTED_REPORT["total_requests"], "total_requests is incorrect"
    assert report["status_counts"] == EXPECTED_REPORT["status_counts"], "status_counts is incorrect"
    assert report["unique_ips"] == EXPECTED_REPORT["unique_ips"], "unique_ips is incorrect"


def test_success_criterion_4_exact_top_paths():
    # Verifies success criterion 4: top_paths must exactly match the required ordered list.
    report = load_report()
    assert report["top_paths"] == EXPECTED_REPORT["top_paths"], "top_paths is incorrect"


TESTS = [
    test_success_criterion_1_valid_json_object,
    test_success_criterion_2_exact_top_level_keys,
    test_success_criterion_3_exact_summary_counts,
    test_success_criterion_4_exact_top_paths,
]


def write_results(results):
    passed = sum(1 for result in results if result["status"] == "passed")
    total = len(results)
    failed = total - passed
    reward = 1 if failed == 0 else 0

    REWARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    REWARD_PATH.write_text(f"{reward}\n", encoding="utf-8")

    ctrf = {
        "results": {
            "tool": {
                "name": "custom-python-verifier",
            },
            "summary": {
                "tests": total,
                "passed": passed,
                "failed": failed,
                "skipped": 0,
            },
            "tests": results,
        }
    }

    CTRF_PATH.write_text(json.dumps(ctrf, indent=2, sort_keys=True), encoding="utf-8")
    return reward


def main():
    results = []

    for test in TESTS:
        try:
            test()
            results.append({
                "name": test.__name__,
                "status": "passed",
            })
        except Exception as exc:
            results.append({
                "name": test.__name__,
                "status": "failed",
                "message": str(exc),
                "trace": traceback.format_exc(),
            })

    reward = write_results(results)
    return 0 if reward == 1 else 1


if __name__ == "__main__":
    sys.exit(main())
