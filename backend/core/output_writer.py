import json
from pathlib import Path
from typing import List, Dict, Any
from core.schemas import Event

def write_events(run_id: str, events: List[Event], output_dir: str = "outputs") -> str:
    Path(output_dir).mkdir(exist_ok=True)
    output_path = Path(output_dir) / f"{run_id}_events.json"
    
    events_data = [e.model_dump() for e in events]
    
    with open(output_path, 'w') as f:
        json.dump(events_data, f, indent=2)
    
    return str(output_path)
