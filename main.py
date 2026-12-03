#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line Only: The Late-for-Work Excuse Contest entry."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late, boss — I got stuck behind my own to-do list, "
    "which had unionized, hired a lawyer, and demanded hazard pay "
    "before letting me leave the house."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters, over the 199 limit"

    primary = Path("/output/entry.txt")
    fallback = Path("./output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)


if __name__ == "__main__":
    main()
