#!/usr/bin/env python3
"""Write one technically-true excuse for being late.

The joke rests on a claim nobody can dispute: no traveller, however
hurried, has ever exceeded the speed of light. Framing that universal
speed limit as the reason for one person's lateness is the whole gag,
so the program simply emits the line, deterministically, every run.
"""

import os

LINE = (
    "Sorry I'm late — I came as fast as physics allows: "
    "not once did I break light speed. Take it up with Einstein."
)


def output_path() -> str:
    """Where the harness expects the entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, limit is 180"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
