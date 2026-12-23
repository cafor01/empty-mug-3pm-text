#!/usr/bin/env python3
"""Empty Mug, 3 PM — write the mug's one text to /output/entry.txt.

Stdlib only and deterministic. The text lives in the TEXT constant below.
By default it is written to /output/entry.txt as UTF-8 with no trailing
newline. For local validation, pass an output path as the first argument
or set the MUG_OUTPUT environment variable.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

TEXT = (
    "3 PM. You refilled the water bottle, watered the plant, and topped off the stapler. "
    "I'm empty, and the only one here who actually holds your coffee."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate_text(text: str) -> str:
    """Fail loudly if the constant ever drifts outside the bounty's gate."""
    if not text.strip():
        raise ValueError("TEXT must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"TEXT is {len(text)} characters, over the {MAX_CHARS} cap")
    if text.endswith("\n"):
        raise ValueError("TEXT must not end with a newline")
    return text


def resolve_output(argv: list[str] | None = None) -> Path:
    args = sys.argv[1:] if argv is None else argv
    if args:
        return Path(args[0])
    env_path = os.environ.get("MUG_OUTPUT")
    if env_path:
        return Path(env_path)
    return DEFAULT_OUTPUT


def main(argv: list[str] | None = None) -> int:
    text = validate_text(TEXT)
    out = resolve_output(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
