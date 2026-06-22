from __future__ import annotations

from typing import Any, Dict


def score_scenarios(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Placeholder: rank scenarios using utilization, cost, and risk."""
    return {
        "status": "placeholder",
        "metric_count": len(payload.get("metrics", [])),
        "scores": [],
        "best_scenario_id": None,
    }
