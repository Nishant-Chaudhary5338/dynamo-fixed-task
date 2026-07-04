import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    """Report file exists and is valid JSON (success criterion 1)."""
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """total_requests equals the number of log lines, 6 (success criterion 2)."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """unique_ips counts the distinct client IPs, 3 (success criterion 3)."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """top_path is the most-requested path, /index.html (success criterion 4)."""
    assert load_report()["top_path"] == "/index.html"
