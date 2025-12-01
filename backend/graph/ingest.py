from graph.neo4j_client import Neo4jClient
from core.config import settings
from core.schemas import Environment, Event
from typing import List

def ingest_to_neo4j(run_id: str, env: Environment, events: List[Event]):
    client = Neo4jClient(settings.NEO4J_URI, settings.NEO4J_USER, settings.NEO4J_PASSWORD)
    
    for host in env.hosts:
        client.create_host_node(run_id, host.model_dump())
    
    for idx, event in enumerate(events):
        event_dict = event.model_dump()
        client.create_event_node(run_id, event_dict, idx)
        
        if event.target:
            client.create_event_target_relationship(run_id, idx, event.target)
    
    client.close()
