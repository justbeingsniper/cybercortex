from neo4j import GraphDatabase
from typing import List, Dict, Any, Tuple

class Neo4jClient:
    def __init__(self, uri: str, user: str, password: str):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
    
    def close(self):
        self.driver.close()
    
    def create_host_node(self, run_id: str, host: Dict[str, Any]):
        with self.driver.session() as session:
            session.run(
                """
                MERGE (h:Host {host_id: $host_id, run_id: $run_id})
                SET h.ip = $ip, h.hostname = $hostname, h.os = $os
                """,
                host_id=host["host_id"],
                run_id=run_id,
                ip=host["ip"],
                hostname=host["hostname"],
                os=host["os"]
            )
    
    def create_event_node(self, run_id: str, event: Dict[str, Any], event_idx: int):
        with self.driver.session() as session:
            session.run(
                """
                CREATE (e:Event {event_id: $event_id, run_id: $run_id})
                SET e.timestamp = $timestamp,
                    e.event_type = $event_type,
                    e.actor = $actor,
                    e.action = $action,
                    e.target = $target,
                    e.mitre_id = $mitre_id
                """,
                event_id=f"{run_id}_event_{event_idx}",
                run_id=run_id,
                timestamp=event["timestamp"],
                event_type=event["event_type"],
                actor=event["actor"],
                action=event["action"],
                target=event.get("target"),
                mitre_id=event.get("mitre_id")
            )
    
    def create_event_target_relationship(self, run_id: str, event_idx: int, target_host: str):
        with self.driver.session() as session:
            session.run(
                """
                MATCH (e:Event {event_id: $event_id, run_id: $run_id})
                MATCH (h:Host {host_id: $target_host, run_id: $run_id})
                MERGE (e)-[:TARGETS]->(h)
                """,
                event_id=f"{run_id}_event_{event_idx}",
                run_id=run_id,
                target_host=target_host
            )
    
    def get_graph_data(self, run_id: str) -> Tuple[List[Dict], List[Dict]]:
        with self.driver.session() as session:
            nodes_result = session.run(
                """
                MATCH (n)
                WHERE n.run_id = $run_id
                RETURN n, labels(n) as labels
                """,
                run_id=run_id
            )
            
            nodes = []
            for record in nodes_result:
                node = dict(record["n"])
                node["label"] = record["labels"][0] if record["labels"] else "Unknown"
                nodes.append(node)
            
            edges_result = session.run(
                """
                MATCH (a)-[r]->(b)
                WHERE a.run_id = $run_id AND b.run_id = $run_id
                RETURN a.host_id as source_host, a.event_id as source_event,
                       b.host_id as target_host, b.event_id as target_event,
                       type(r) as rel_type
                """,
                run_id=run_id
            )
            
            edges = []
            for record in edges_result:
                edge = {
                    "source": record["source_host"] or record["source_event"],
                    "target": record["target_host"] or record["target_event"],
                    "type": record["rel_type"]
                }
                edges.append(edge)
            
            return nodes, edges
