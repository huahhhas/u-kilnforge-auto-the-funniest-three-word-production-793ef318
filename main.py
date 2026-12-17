#!/usr/bin/env python3
"""Three-word production outage alert, plus its parenthetical reason."""

import os
from pathlib import Path

LINE = "Rollback Needs Rollback (the bug brought friends)"


def main() -> None:
    chosen = os.environ.get("ENTRY_OUTPUT") or os.environ.get("OUTPUT_DIR")
    if chosen:
        candidate = Path(chosen)
        target = candidate if candidate.suffix else candidate / "entry.txt"
    else:
        target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    assert len(LINE) <= 140
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
