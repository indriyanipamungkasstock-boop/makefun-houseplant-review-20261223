#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Writes exactly one line: the annual performance review a houseplant
would file about the person keeping it alive. Prints it to stdout and
writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only.
"""

import os

MAX_CHARS = 200

LINE = (
    "Exceeds expectations on resilience, surviving a three-week holiday "
    "without water, but needs a development plan for light placement, "
    "watering, and the yellowing leaves he calls character."
)


def resolve_output_dir() -> str:
    """Pick the output directory, falling back gracefully.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise /output (the grader's
    mount). If that directory cannot be created (e.g. read-only root),
    fall back to ./output next to this script so the run still produces
    a verifiable entry instead of crashing.
    """
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    for candidate in (preferred, os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError(f"could not create any output directory (tried {preferred!r} and ./output)")


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (found a line break)")
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS}-character limit")
    out_dir = resolve_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back verification: confirm what landed on disk is exactly the line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError(
            f"read-back mismatch: entry.txt holds {len(written)} characters, "
            f"expected the {len(line)}-character entry line"
        )
    print(line)


if __name__ == "__main__":
    main()
