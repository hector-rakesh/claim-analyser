from __future__ import annotations

import io
import re
from pathlib import Path
from typing import Any, BinaryIO, Dict, List, Optional, Union

import pandas as pd
from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine

from ..database import get_engine, resolve_db_path

FileSource = Union[str, Path, BinaryIO, io.BytesIO]

EXCEL_EXTENSIONS = {".xlsx", ".xls", ".xlsm"}
CSV_EXTENSIONS = {".csv"}


def _sanitize_table_name(name: str) -> str:
    cleaned = re.sub(r"[^0-9a-zA-Z_]", "_", name.strip())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    if not cleaned:
        raise ValueError("table name cannot be empty")
    if cleaned[0].isdigit():
        cleaned = f"t_{cleaned}"
    return cleaned


def _sanitize_column_names(frame: pd.DataFrame) -> pd.DataFrame:
    renamed = frame.copy()
    renamed.columns = [_sanitize_table_name(str(column)) for column in renamed.columns]
    return renamed


def _read_csv(source: FileSource) -> pd.DataFrame:
    if isinstance(source, (str, Path)):
        return pd.read_csv(source)
    return pd.read_csv(source)


def _read_excel_sheets(source: FileSource) -> Dict[str, pd.DataFrame]:
    if isinstance(source, (str, Path)):
        sheets = pd.read_excel(source, sheet_name=None)
    else:
        sheets = pd.read_excel(source, sheet_name=None)

    if not sheets:
        raise ValueError("workbook contains no sheets")

    return {str(sheet_name): frame for sheet_name, frame in sheets.items()}


def _load_frame(
    engine: Engine,
    frame: pd.DataFrame,
    table_name: str,
    *,
    if_exists: str,
) -> Dict[str, Any]:
    safe_table = _sanitize_table_name(table_name)
    cleaned = _sanitize_column_names(frame)

    cleaned.to_sql(safe_table, engine, if_exists=if_exists, index=False)

    return {
        "table": safe_table,
        "source_name": table_name,
        "rows_loaded": len(cleaned),
        "columns": list(cleaned.columns),
    }


def load_csv_to_database(
    csv_source: FileSource,
    table_name: str,
    *,
    db_path: Optional[Union[str, Path]] = None,
    if_exists: str = "replace",
) -> Dict[str, Any]:
    """Load a single CSV file into SQLite using SQLAlchemy."""
    resolved_db = resolve_db_path(db_path)
    engine = get_engine(resolved_db)
    frame = _read_csv(csv_source)
    loaded = _load_frame(engine, frame, table_name, if_exists=if_exists)

    return {
        "status": "loaded",
        "database": str(resolved_db),
        "file_type": "csv",
        "if_exists": if_exists,
        "tables": [loaded],
    }


def load_excel_to_database(
    excel_source: FileSource,
    *,
    db_path: Optional[Union[str, Path]] = None,
    if_exists: str = "replace",
) -> Dict[str, Any]:
    """Load each Excel tab as a SQLite table named after the tab."""
    resolved_db = resolve_db_path(db_path)
    engine = get_engine(resolved_db)
    sheets = _read_excel_sheets(excel_source)

    loaded_tables: List[Dict[str, Any]] = []
    for sheet_name, frame in sheets.items():
        if frame.empty and len(frame.columns) == 0:
            continue
        loaded_tables.append(_load_frame(engine, frame, sheet_name, if_exists=if_exists))

    if not loaded_tables:
        raise ValueError("no non-empty sheets found in workbook")

    return {
        "status": "loaded",
        "database": str(resolved_db),
        "file_type": "excel",
        "if_exists": if_exists,
        "tables": loaded_tables,
    }


def load_file_to_database(
    file_source: FileSource,
    *,
    filename: Optional[str] = None,
    table_name: Optional[str] = None,
    db_path: Optional[Union[str, Path]] = None,
    if_exists: str = "replace",
) -> Dict[str, Any]:
    """Load CSV or Excel into SQLite. Excel tabs become table names."""
    extension = ""
    if filename:
        extension = Path(filename).suffix.lower()

    if extension in EXCEL_EXTENSIONS:
        return load_excel_to_database(
            file_source,
            db_path=db_path,
            if_exists=if_exists,
        )

    if extension in CSV_EXTENSIONS:
        resolved_name = table_name or Path(filename or "uploaded_csv").stem
        return load_csv_to_database(
            file_source,
            table_name=resolved_name,
            db_path=db_path,
            if_exists=if_exists,
        )

    raise ValueError("supported file types: .csv, .xlsx, .xls, .xlsm")


def list_tables(db_path: Optional[Union[str, Path]] = None) -> Dict[str, Any]:
    """List tables available in the SQLite database."""
    resolved_db = resolve_db_path(db_path)
    if not resolved_db.exists():
        return {"status": "empty", "database": str(resolved_db), "tables": []}

    engine = get_engine(resolved_db)
    inspector = inspect(engine)
    tables = inspector.get_table_names()

    return {"status": "ok", "database": str(resolved_db), "tables": tables}


def preview_table(
    table_name: str,
    *,
    db_path: Optional[Union[str, Path]] = None,
    limit: int = 10,
) -> Dict[str, Any]:
    """Return a small preview of rows from a SQLite table."""
    resolved_db = resolve_db_path(db_path)
    safe_table = _sanitize_table_name(table_name)

    if not resolved_db.exists():
        raise FileNotFoundError(f"Database not found: {resolved_db}")

    engine = get_engine(resolved_db)
    inspector = inspect(engine)
    if safe_table not in inspector.get_table_names():
        raise ValueError(f"Table not found: {safe_table}")

    with engine.connect() as connection:
        total_rows = connection.execute(
            text(f'SELECT COUNT(*) FROM "{safe_table}"')
        ).scalar_one()
        preview = pd.read_sql_query(
            text(f'SELECT * FROM "{safe_table}" LIMIT :limit'),
            connection,
            params={"limit": limit},
        )

    rows: List[Dict[str, Any]] = preview.to_dict(orient="records")
    return {
        "status": "ok",
        "database": str(resolved_db),
        "table": safe_table,
        "total_rows": int(total_rows),
        "preview_limit": limit,
        "rows": rows,
    }
