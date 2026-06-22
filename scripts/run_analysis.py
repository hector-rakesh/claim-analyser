from __future__ import annotations

import json
import sys
from pathlib import Path


def _ensure_src_on_path() -> None:
    root = Path(__file__).resolve().parents[1]
    src = root / "src"
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))


def main() -> None:
    _ensure_src_on_path()
    from etl_worker.services.parser_service import run

    root = Path(__file__).resolve().parents[1]
    sample_dir = root / "sample-input"

    content = {
        "member_summary_path": str(sample_dir / "MemberSummary.json"),
        "claims_data_path": str(sample_dir / "ClaimsData.json"),
    }

    result = run(content)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
