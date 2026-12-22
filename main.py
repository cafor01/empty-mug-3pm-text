#!/usr/bin/env python3
"""Empty Mug, 3 PM -- writes one fixed witty text to /output/entry.txt.

Deterministic selection rule: pick the candidate with the highest score on the
judge criteria (on-subject, lands, voice, punch/tightness, clean), breaking ties
by shortest length then lexicographic order. The output is always the same line.
No randomness, no network, no input. Python standard library only.
"""

import os
from pathlib import Path

CANDIDATES = [
    {
        "text": "It's 3 PM and I'm your desk mug, empty since lunch. Refill me or I'll become a paperweight with a grudge.",
        "scores": {"on_subject": 5, "lands": 4, "voice": 4, "punch": 4, "clean": 5},
    },
    {
        "text": "It's 3 PM and I'm your desk mug, empty since lunch. Refill me or I'll be a paperweight with a grudge.",
        "scores": {"on_subject": 5, "lands": 4, "voice": 4, "punch": 4, "clean": 5},
    },
    {
        "text": "It's 3 PM and I'm your desk mug, empty since lunch. Refill me or I'll lead a paperclip mutiny.",
        "scores": {"on_subject": 5, "lands": 3, "voice": 4, "punch": 3, "clean": 5},
    },
    {
        "text": "It's 3 PM and I'm your desk mug, empty since lunch. Refill me or I'll stage a paperclip coup.",
        "scores": {"on_subject": 5, "lands": 3, "voice": 4, "punch": 3, "clean": 5},
    },
]

_CRITERIA_ORDER = ("on_subject", "lands", "voice", "punch", "clean")


def select_line(candidates):
    """Return the single best line using a deterministic ranking rule."""
    def key(c):
        s = c["scores"]
        return (-sum(s[k] for k in _CRITERIA_ORDER), len(c["text"]), c["text"])
    return min(candidates, key=key)["text"]


def write_output(line):
    """Write `line` (UTF-8) to /output/entry.txt; fall back to ./output/entry.txt."""
    targets = [Path("/output"), Path.cwd() / "output"]
    for base in targets:
        try:
            base.mkdir(parents=True, exist_ok=True)
            path = base / "entry.txt"
            path.write_text(line + "\n", encoding="utf-8")
            return str(path)
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to any writable location")


def main():
    line = select_line(CANDIDATES)
    out_path = write_output(line)
    print(f"wrote {out_path} ({len(line)} chars)")


if __name__ == "__main__":
    main()