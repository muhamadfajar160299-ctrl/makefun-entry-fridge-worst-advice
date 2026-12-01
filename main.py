#!/usr/bin/env python3
"""Copy the bundled one-line entry into the grader's output directory."""

import os
from pathlib import Path

SOURCE_NAME = "entry.txt"
DEFAULT_OUTPUT = "/output"


def _resolve_output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path(DEFAULT_OUTPUT)


def main():
    here = Path(__file__).resolve().parent
    payload = (here / SOURCE_NAME).read_bytes()
    target_dir = _resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / SOURCE_NAME
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
