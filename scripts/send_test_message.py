from __future__ import annotations

import json
import os
from redis import from_url


def main() -> None:
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    input_queue = os.getenv("INPUT_QUEUE", "etl:in")

    r = from_url(redis_url, decode_responses=True, protocol=2)
    msg = {
        "system_name": "analyser",
        "content": {
            "member_id": "  12345 ",
            "notes": "  hello world  ",
            "nested": {"a": "  x  ", "b": ["  y ", " z  "]},
        },
        "metadata": {"source": "send_test_message"},
    }
    r.rpush(input_queue, json.dumps(msg, ensure_ascii=False))
    print(f"pushed 1 message to {input_queue!r}")


if __name__ == "__main__":
    main()

