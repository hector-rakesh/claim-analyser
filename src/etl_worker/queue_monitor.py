from __future__ import annotations

import json
import time
from typing import Optional, Tuple

from redis.exceptions import ConnectionError as RedisConnectionError
from redis.exceptions import TimeoutError as RedisTimeoutError

from .config import INPUT_QUEUE, OUTPUT_QUEUE
from .redis_client import get_redis


def _consume_one(queue_name: str, block_seconds: int = 10) -> Optional[Tuple[str, str]]:
    r = get_redis()
    try:
        item = r.blpop(queue_name, timeout=block_seconds)
    except RedisTimeoutError:
        return None
    if not item:
        return None
    name, raw = item
    return name, raw


def _display_message(label: str, queue_name: str, raw: str) -> None:
    print(f"\n[{label}] message from {queue_name!r} @ {time.strftime('%H:%M:%S')}", flush=True)
    try:
        parsed = json.loads(raw)
        print(json.dumps(parsed, indent=2, ensure_ascii=False), flush=True)
    except json.JSONDecodeError:
        print(raw, flush=True)


def run_monitor(queue_name: str, label: str) -> None:
    print(f"[{label}] listening on {queue_name!r} (Ctrl+C to stop)", flush=True)
    backoff_s = 1.0

    while True:
        try:
            item = _consume_one(queue_name, block_seconds=10)
            backoff_s = 1.0
        except RedisConnectionError as e:
            print(
                f"[{label}] redis connection error: {e}. retrying in {backoff_s:.0f}s",
                flush=True,
            )
            time.sleep(backoff_s)
            backoff_s = min(backoff_s * 2, 30.0)
            continue

        if item is None:
            continue

        _, raw = item
        _display_message(label, queue_name, raw)


def run_input_monitor() -> None:
    run_monitor(INPUT_QUEUE, "monitor-in")


def run_output_monitor() -> None:
    run_monitor(OUTPUT_QUEUE, "monitor-out")
