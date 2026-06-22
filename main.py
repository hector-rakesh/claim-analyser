from __future__ import annotations

import os
import sys
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI


def _ensure_src_on_path() -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(root, "src")
    if src not in sys.path:
        sys.path.insert(0, src)


_ensure_src_on_path()

from etl_worker.routers import ROUTERS


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(title="Claim Analyser", lifespan=lifespan)

for router in ROUTERS:
    app.include_router(router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, log_level="debug", reload=True)
