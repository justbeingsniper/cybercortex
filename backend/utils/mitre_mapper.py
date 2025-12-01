from core.schemas import Event
from typing import List

MITRE_MAPPING = {
    "scan": "T1046",
    "exploit": "T1190",
    "escalate": "T1068",
    "lateral_move": "T1021",
    "exfiltrate": "T1041",
    "monitor": "T1040",
    "block": "T1562.004",
    "isolate": "T1562",
    "patch": "M1051"
}

def map_events_to_mitre(events: List[Event]) -> List[Event]:
    for event in events:
        action = event.action
        if action in MITRE_MAPPING:
            event.mitre_id = MITRE_MAPPING[action]
    
    return events
