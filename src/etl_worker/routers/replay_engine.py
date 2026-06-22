from typing import Any, Dict

from fastapi import APIRouter, Body, HTTPException

from etl_worker.services.replay_engine import replay_claims

router = APIRouter(prefix="/replay-engine", tags=["replay-engine"])


@router.post("/replay")
async def replay_historical_claims(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    try:
        return replay_claims(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
