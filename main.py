#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry."""

import os
from pathlib import Path

LINE = (
    "Morning! I told the coffee maker you would be up at five, "
    "so please do not embarrass me in front of the other appliances."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("."), LINE
    assert LINE == LINE.strip()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
