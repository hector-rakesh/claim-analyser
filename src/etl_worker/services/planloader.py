from __future__ import annotations

from typing import Any, Dict, Optional

from ..models import Plan

DEFAULT_PLAN = Plan(coinsurance_percent=12.0, deductible=50.0, copay=15.0)


def load_plan(content: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Placeholder: load baseline plan with optional overrides."""
    return {
        "status": "placeholder",
        "plan": DEFAULT_PLAN.to_dict(),
        "overrides_received": content or {},
    }
