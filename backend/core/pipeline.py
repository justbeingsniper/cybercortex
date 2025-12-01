from core.file_loader import load_all_data
from core.env_normalizer import normalize_environment
from core.event_simulator import simulate_events
from core.output_writer import write_events
from utils.rl_loader import load_policies
from utils.mitre_mapper import map_events_to_mitre
from graph.ingest import ingest_to_neo4j
from typing import Dict, Any

def run_simulation(run_id: str) -> Dict[str, Any]:
    data = load_all_data()
    
    env = normalize_environment(data)
    
    red_policy, blue_policy = load_policies()
    
    events, stats = simulate_events(env, red_policy, blue_policy)
    
    events_with_mitre = map_events_to_mitre(events)
    
    output_path = write_events(run_id, events_with_mitre)
    
    ingest_to_neo4j(run_id, env, events_with_mitre)
    
    return {
        "run_id": run_id,
        "events": [e.model_dump() for e in events_with_mitre],
        "stats": stats,
        "output_path": output_path
    }
