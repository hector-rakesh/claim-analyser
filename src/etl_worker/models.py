from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class QueueMessage:
    system_name: str
    content: Any
    metadata: Dict[str, Any] = field(default_factory=dict)
    stage: Optional[str] = None

