from typing import Any, Dict

from fastapi import APIRouter, Body, HTTPException

from etl_worker.services.planloader import load_plan

router = APIRouter(prefix="/plan-loader", tags=["plan-loader"])


@router.post("/load")
async def load_baseline_plan(payload: Dict[str, Any] = Body(default_factory=dict)) -> Dict[str, Any]:
    try:
        return load_plan(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
