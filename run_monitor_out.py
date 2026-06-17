from __future__ import annotations

import os
import sys


def _ensure_src_on_path() -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(root, "src")
    if src not in sys.path:
        sys.path.insert(0, src)


def main() -> None:
    _ensure_src_on_path()
    from etl_worker.queue_monitor import run_output_monitor

    run_output_monitor()


if __name__ == "__main__":
    main()
