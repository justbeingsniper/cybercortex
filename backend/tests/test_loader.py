import pytest
from core.file_loader import load_all_data

def test_load_data():
    try:
        data = load_all_data()
        assert "ground_truth" in data
        assert "firewall_logs" in data
        assert "siem_logs" in data
        assert "cve_feed" in data
        assert "threat_intel" in data
    except FileNotFoundError:
        pytest.skip("Data files not present")
