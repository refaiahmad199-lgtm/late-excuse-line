#!/usr/bin/env python3
"""The Funniest Excuse for Being Late — one-line entry for make.fun."""

import os
from pathlib import Path

LINE = (
    "Sorry, my cat sat on my clean shirt at 6:47 and started purring — "
    "moving a sleeping cat before coffee is a crime in this house."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
