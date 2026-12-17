#!/usr/bin/env python3
"""Write the final one-line entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "[P1] I typed 'erase everything' to make room for a fishing game I quit the next day, losing Grandma's last voicemail — please make 'everything' mean less"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
