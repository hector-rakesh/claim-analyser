from __future__ import annotations

from typing import Any, Dict


def _clean_value(value: Any) -> Any:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        return {str(k).strip(): _clean_value(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_clean_value(v) for v in value]
    return value


def parse_and_clean(content: Any) -> Dict[str, Any]:
    """
    Normalize inbound analyser content:
    - ensure top-level is a dict
    - strip whitespace from strings
    - recursively clean dict/list values
    """
    if content is None:
        return {}
    if not isinstance(content, dict):
        return {"value": _clean_value(content)}
    return _clean_value(content)


def run(content: Any) -> Dict[str, Any]:
    """Entry point for the claim analyser pipeline."""
    cleaned = parse_and_clean(content)
    return {
        "stage": "parsed",
        "content": cleaned,
    }
