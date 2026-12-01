#!/usr/bin/env python3
"""Copy the bundled one-line entry into the grader's output directory."""

import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    payload = source.read_bytes()
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
