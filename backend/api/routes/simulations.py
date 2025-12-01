from fastapi import APIRouter, HTTPException
from core.pipeline import run_simulation
from core.schemas import SimulationResponse
import uuid

router = APIRouter()

simulation_cache = {}

@router.post("/run", response_model=SimulationResponse)
async def run_simulation_endpoint():
    try:
        run_id = str(uuid.uuid4())
        result = run_simulation(run_id)
        simulation_cache[run_id] = result
        return SimulationResponse(
            run_id=run_id,
            status="completed",
            total_events=len(result["events"]),
            red_actions=result["stats"]["red_actions"],
            blue_actions=result["stats"]["blue_actions"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{run_id}/events")
async def get_events(run_id: str):
    if run_id not in simulation_cache:
        raise HTTPException(status_code=404, detail="Run not found")
    return {"events": simulation_cache[run_id]["events"]}
