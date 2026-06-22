from __future__ import annotations

import json
import time
from typing import Any, Dict, Optional, Tuple

from redis.exceptions import ConnectionError as RedisConnectionError
from redis.exceptions import TimeoutError as RedisTimeoutError

from .config import INPUT_QUEUE, OUTPUT_QUEUE
from .redis_client import get_redis
from .services.parser_service import run


def _decode_message(raw: str) -> Optional[Dict[str, Any]]:
    try:
        data = json.loads(raw)
        if not isinstance(data, dict):
            return None
        return data
    except Exception:
        return None


def _encode_message(data: Dict[str, Any]) -> str:
    return json.dumps(data, ensure_ascii=False)


def _consume_one(block_seconds: int = 5) -> Optional[Tuple[str, str]]:
    r = get_redis()
    try:
        item = r.blpop(INPUT_QUEUE, timeout=block_seconds)
    except RedisTimeoutError:
        return None
    if not item:
        return None
    queue_name, raw = item
    return queue_name, raw


def _publish_output(payload: Dict[str, Any]) -> None:
    r = get_redis()
    r.rpush(OUTPUT_QUEUE, _encode_message(payload))


def process_message(raw: str) -> Optional[Dict[str, Any]]:
    msg = _decode_message(raw)
    if not msg:
        return None

    system_name = msg.get("system_name")
    if system_name != "analyser":
        return None

    content = msg.get("content")
    metadata = msg.get("metadata") if isinstance(msg.get("metadata"), dict) else {}

    result = run(content)

    out: Dict[str, Any] = {
        "system_name": system_name,
        "stage": result.get("stage", "parsed"),
        "content": result.get("content", {}),
        "metadata": {**metadata, "processed_at_epoch": int(time.time())},
    }
    return out


def run_forever() -> None:
    print(f"[worker] consuming from {INPUT_QUEUE!r}, publishing to {OUTPUT_QUEUE!r}", flush=True)
    backoff_s = 1.0
    while True:
        try:
            item = _consume_one(block_seconds=10)
            backoff_s = 1.0
        except RedisConnectionError as e:
            print(
                f"[worker] redis connection error: {e}. retrying in {backoff_s:.0f}s",
                flush=True,
            )
            time.sleep(backoff_s)
            backoff_s = min(backoff_s * 2, 30.0)
            continue

        if item is None:
            continue

        _, raw = item
        out = process_message(raw)
        if out is None:
            continue

        try:
            _publish_output(out)
        except RedisConnectionError as e:
            print(f"[worker] redis publish error: {e}. message dropped", flush=True)
            continue

        print(f"[worker] claim analysis complete — stage: {out.get('stage', '?')}", flush=True)


if __name__ == "__main__":
    run_forever()
