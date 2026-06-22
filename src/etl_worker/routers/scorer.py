from typing import Any, Dict

from fastapi import APIRouter, Body, HTTPException

from etl_worker.services.scorer import score_scenarios

router = APIRouter(prefix="/scorer", tags=["scorer"])


@router.post("/score")
async def score_plan_scenarios(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    try:
        return score_scenarios(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
