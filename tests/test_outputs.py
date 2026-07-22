import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_success_criterion_1_report_format():
    """Success criterion 1: report.json is valid JSON with exactly the required keys."""
    assert REPORT_PATH.is_file(), "missing /app/report.json"

    try:
        report = load_report()
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc

    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    report = load_report()

    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    report = load_report()

    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path equals the most frequently requested URL path."""
    report = load_report()

    assert isinstance(report["top_path"], str)
    assert report["top_path"] == "/index.html"
