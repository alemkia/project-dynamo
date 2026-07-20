import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _expected_summary():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_file_exists():
    """instruction.md: "Save your findings to /app/report.json"."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_json_object():
    """instruction.md: "...as a JSON object..."."""
    try:
        data = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}") from e
    assert isinstance(data, dict), (
        f"report.json must contain a JSON object, got {type(data).__name__}"
    )


def test_report_has_exactly_required_keys():
    """instruction.md: "...with exactly these keys: total_requests, unique_ips, top_path"."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == REQUIRED_KEYS, (
        f"expected exactly keys {sorted(REQUIRED_KEYS)}, got {sorted(data.keys())}"
    )


def test_total_requests_is_correct_integer():
    """instruction.md: "total_requests: total number of log lines (integer)"."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_summary()["total_requests"]
    value = data.get("total_requests")
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"total_requests must be an integer, got {value!r} ({type(value).__name__})"
    )
    assert value == expected, f"total_requests: expected {expected!r}, got {value!r}"


def test_unique_ips_is_correct_integer():
    """instruction.md: "unique_ips: number of distinct client IPs (integer)"."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_summary()["unique_ips"]
    value = data.get("unique_ips")
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"unique_ips must be an integer, got {value!r} ({type(value).__name__})"
    )
    assert value == expected, f"unique_ips: expected {expected!r}, got {value!r}"


def test_top_path_is_correct_string():
    """instruction.md: "top_path: the single most frequently requested path (string)"."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_summary()["top_path"]
    value = data.get("top_path")
    assert isinstance(value, str), (
        f"top_path must be a string, got {value!r} ({type(value).__name__})"
    )
    assert value == expected, f"top_path: expected {expected!r}, got {value!r}"
