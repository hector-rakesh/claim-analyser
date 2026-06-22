from typing import Any, Dict

from fastapi import APIRouter, Body, HTTPException

from etl_worker.services.metrics import compute_metrics

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.post("/compute")
async def compute_scenario_metrics(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    try:
        return compute_metrics(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
