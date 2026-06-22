import io
from typing import Any, Dict, Optional

from fastapi import APIRouter, File, HTTPException, Query, UploadFile

from etl_worker.services.db_loader import list_tables, load_file_to_database, preview_table

router = APIRouter(prefix="/db-loader", tags=["db-loader"])

SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls", ".xlsm"}


@router.post("/upload")
async def upload_data_file(
    file: UploadFile = File(...),
    table_name: Optional[str] = Query(
        None,
        description="Optional table name for CSV uploads. Excel tabs use sheet names.",
    ),
    if_exists: str = Query("replace", pattern="^(replace|append|fail)$"),
) -> Dict[str, Any]:
    if not file.filename:
        raise HTTPException(status_code=400, detail="filename is required")

    extension = file.filename.lower().rsplit(".", 1)[-1]
    dotted = f".{extension}"
    if dotted not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Supported file types: .csv, .xlsx, .xls, .xlsm",
        )

    if dotted == ".csv" and not table_name:
        table_name = file.filename.rsplit(".", 1)[0]

    try:
        raw = await file.read()
        return load_file_to_database(
            io.BytesIO(raw),
            filename=file.filename,
            table_name=table_name,
            if_exists=if_exists,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e


@router.get("/tables")
async def get_tables() -> Dict[str, Any]:
    try:
        return list_tables()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e


@router.get("/tables/{table_name}")
async def get_table_preview(
    table_name: str,
    limit: int = Query(10, ge=1, le=100),
) -> Dict[str, Any]:
    try:
        return preview_table(table_name, limit=limit)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
