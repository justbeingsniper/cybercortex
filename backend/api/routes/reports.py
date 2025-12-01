from fastapi import APIRouter, HTTPException
from api.routes.simulations import simulation_cache
from utils.report_generator import generate_report

router = APIRouter()

@router.get("/{run_id}")
async def get_report(run_id: str):
    if run_id not in simulation_cache:
        raise HTTPException(status_code=404, detail="Run not found")
    report = generate_report(simulation_cache[run_id])
    return {"run_id": run_id, "report": report}
