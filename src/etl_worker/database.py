from __future__ import annotations

from pathlib import Path
from typing import Optional, Union

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from .config import SQLITE_DB_PATH


def resolve_db_path(db_path: Optional[Union[str, Path]] = None) -> Path:
    path = Path(db_path or SQLITE_DB_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def get_engine(db_path: Optional[Union[str, Path]] = None) -> Engine:
    resolved = resolve_db_path(db_path)
    return create_engine(f"sqlite:///{resolved.as_posix()}", future=True)
