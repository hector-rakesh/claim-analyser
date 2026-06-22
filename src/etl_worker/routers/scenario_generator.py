from typing import Any, Dict

from fastapi import APIRouter, Body, HTTPException

from etl_worker.services.scenario_generator import generate_scenarios

router = APIRouter(prefix="/scenario-generator", tags=["scenario-generator"])


@router.post("/generate")
async def generate_plan_scenarios(payload: Dict[str, Any] = Body(default_factory=dict)) -> Dict[str, Any]:
    try:
        plan = payload.get("plan") if isinstance(payload.get("plan"), dict) else payload
        return generate_scenarios(plan)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
