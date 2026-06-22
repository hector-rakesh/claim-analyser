from __future__ import annotations

import json
import os
from pathlib import Path

from redis import from_url


def main() -> None:
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    input_queue = os.getenv("INPUT_QUEUE", "etl:in")

    root = Path(__file__).resolve().parents[1]
    sample_dir = root / "sample-input"

    msg = {
        "system_name": "analyser",
        "content": {
            "member_summary_path": str(sample_dir / "MemberSummary.json"),
            "claims_data_path": str(sample_dir / "ClaimsData.json"),
            "plan": {
                "coinsurance_percent": 12,
                "deductible": 50,
                "copay": 15,
            },
        },
        "metadata": {"source": "send_test_message"},
    }

    r = from_url(redis_url, decode_responses=True, protocol=2)
    r.rpush(input_queue, json.dumps(msg, ensure_ascii=False))
    print(f"pushed analysis job to {input_queue!r}")


if __name__ == "__main__":
    main()
