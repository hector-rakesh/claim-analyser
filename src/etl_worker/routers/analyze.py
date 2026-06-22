import json
from typing import Any, Dict

from fastapi import APIRouter, Body, File, HTTPException, UploadFile

from etl_worker.services.parser_service import run

router = APIRouter(prefix="/analyze", tags=["analyze"])


@router.post("")
async def analyze_claims(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    try:
        return run(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)) -> Dict[str, Any]:
    try:
        raw = await file.read()
        content = json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON: {e}") from e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e

    try:
        return run(content)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
