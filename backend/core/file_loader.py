import json
from pathlib import Path
from typing import Dict, Any
from core.config import settings

def load_json(filename: str) -> Any:
    path = Path(settings.DATA_DIR) / filename
    with open(path, 'r') as f:
        return json.load(f)

def load_all_data() -> Dict[str, Any]:
    return {
        "ground_truth": load_json("ground_truth.json"),
        "firewall_logs": load_json("firewall_logs.json"),
        "siem_logs": load_json("siem_logs.json"),
        "cve_feed": load_json("cve_feed.json"),
        "threat_intel": load_json("threat_intel.json")
    }
