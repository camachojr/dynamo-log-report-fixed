import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def read_report() -> object:
    assert REPORT_PATH.exists(), "missing /app/report.json"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_success_criterion_1_report_format():
    """Success criterion 1: valid JSON object with exactly the required keys."""
    report = read_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests counts all non-empty request lines."""
    report = read_report()
    assert isinstance(report, dict)
    assert type(report.get("total_requests")) is int
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips counts distinct first-field client IPs."""
    report = read_report()
    assert isinstance(report, dict)
    assert type(report.get("unique_ips")) is int
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path is the most frequently requested URL path."""
    report = read_report()
    assert isinstance(report, dict)
    assert isinstance(report.get("top_path"), str)
    assert report["top_path"] == "/index.html"
