#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late: my toddler hid my shoe; twenty minutes later I found it in the fridge, chilling with the milk."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
