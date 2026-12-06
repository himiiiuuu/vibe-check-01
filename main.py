#!/usr/bin/env python3
"""vibe-check-01: one file, one line, one vibe.

The whole joke lives in THE_VIBE below. main() just delivers it
and clocks out -- a courier, not a chef. No helpers, no config,
no second file pretending it was load-bearing.
"""

from pathlib import Path

# The entire joke. main() is not allowed to improvise.
THE_VIBE = (
    "My codebase is one file where the entire joke lives in a "
    "constant called THE_VIBE and main() just delivers it and "
    "clocks out \u2014 a food truck with a one-item menu and no regrets."
)

OUTPUT = Path("/output/entry.txt")


def deliver(line: str) -> None:
    """Hand the line to the judge, no small talk."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    deliver(THE_VIBE)


if __name__ == "__main__":
    main()
