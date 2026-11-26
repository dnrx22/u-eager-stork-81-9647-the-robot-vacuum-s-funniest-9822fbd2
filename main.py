#!/usr/bin/env python3
"""Write the robot vacuum's excuse to entry.txt.

One line, at most 120 Unicode code points, no network, deterministic:
every run writes the exact same bytes.
"""

import os
import sys

LINE = (
    "That spot is not dirt. It is a load-bearing crumb. "
    "I refuse to be responsible for the collapse."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
