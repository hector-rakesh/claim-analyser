from fastapi import APIRouter

from .analyze import router as analyze_router
from .db_loader import router as db_loader_router
from .metrics import router as metrics_router
from .planloader import router as planloader_router
from .replay_engine import router as replay_engine_router
from .scenario_generator import router as scenario_generator_router
from .scorer import router as scorer_router

ROUTERS: list[APIRouter] = [
    analyze_router,
    planloader_router,
    scenario_generator_router,
    replay_engine_router,
    metrics_router,
    scorer_router,
    db_loader_router,
]

__all__ = [
    "ROUTERS",
    "analyze_router",
    "db_loader_router",
    "metrics_router",
    "planloader_router",
    "replay_engine_router",
    "scenario_generator_router",
    "scorer_router",
]
