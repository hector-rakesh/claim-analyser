from __future__ import annotations

import json
import os
from redis import from_url


def main() -> None:
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    input_queue = os.getenv("INPUT_QUEUE", "etl:in")
    output_queue = os.getenv("OUTPUT_QUEUE", "etl:out")

    r = from_url(redis_url, decode_responses=True, protocol=2, socket_timeout=5)

    print(f"redis: {redis_url}")
    print(f"input queue:  {input_queue!r}  len={r.llen(input_queue)}")
    print(f"output queue: {output_queue!r} len={r.llen(output_queue)}")

    for name in (input_queue, output_queue):
        items = r.lrange(name, 0, -1)
        if not items:
            continue
        print(f"\n{name}:")
        for i, item in enumerate(items):
            try:
                print(f"  [{i}] {json.dumps(json.loads(item), indent=2)}")
            except json.JSONDecodeError:
                print(f"  [{i}] {item}")


if __name__ == "__main__":
    main()
