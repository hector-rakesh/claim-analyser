from __future__ import annotations

from typing import Any, Dict, List, Optional

from ..models import Plan, Scenario


def generate_scenarios(plan: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Placeholder: generate baseline and preset scenarios A–E."""
    baseline = Plan(**(plan or Plan().to_dict()))
    scenarios: List[Scenario] = [
        Scenario(
            id="baseline",
            name="Baseline Plan",
            purpose="Current plan parameters",
            plan=baseline,
        )
    ]
    return {
        "status": "placeholder",
        "scenarios": [scenario.to_dict() for scenario in scenarios],
    }
