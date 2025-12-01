from fastapi import APIRouter, HTTPException
from graph.neo4j_client import Neo4jClient
from core.config import settings

router = APIRouter()

@router.get("/{run_id}")
async def get_graph(run_id: str):
    try:
        client = Neo4jClient(settings.NEO4J_URI, settings.NEO4J_USER, settings.NEO4J_PASSWORD)
        nodes, edges = client.get_graph_data(run_id)
        client.close()
        return {"nodes": nodes, "edges": edges}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
