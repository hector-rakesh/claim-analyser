from __future__ import annotations

import os


def env(name: str, default: str) -> str:
    value = os.getenv(name)
    return default if value is None or value == "" else value


REDIS_URL = env("REDIS_URL", "redis://localhost:6379/0")
INPUT_QUEUE = env("INPUT_QUEUE", "etl:in")
OUTPUT_QUEUE = env("OUTPUT_QUEUE", "etl:out")
SQLITE_DB_PATH = env("SQLITE_DB_PATH", "data/claim_analyser.db")
