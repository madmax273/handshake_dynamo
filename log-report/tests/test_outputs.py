import json
from pathlib import Path


def test_report_exists():
    """Verify success criterion 1: The report must be saved as a valid JSON file at the absolute path /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """Verify success criterion 2: The report must contain a non-empty JSON object."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_contents():
    """Verify success criterion 3: The report must contain the exact correct values for total_requests, unique_ips, and top_path."""
    report_path = Path("/app/report.json")
    try:
        with open(report_path) as f:
            data = json.load(f)
    except Exception as e:
        assert False, f"Failed to parse report.json as JSON: {e}"

    assert isinstance(data, dict), "report.json must be a JSON object"
    assert data.get("total_requests") == 6, f"Expected total_requests to be 6, got {data.get('total_requests')}"
    assert data.get("unique_ips") == 3, f"Expected unique_ips to be 3, got {data.get('unique_ips')}"
    assert data.get("top_path") == "/index.html", f"Expected top_path to be '/index.html', got {data.get('top_path')}"
