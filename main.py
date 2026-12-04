#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a one-line late-for-work excuse."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my alarm snoozed, my bus ghosted me, and the lift took "
    "the scenic route, so technically three colleagues delayed me first."
)


def main() -> None:
    assert "\n" not in EXCUSE
    assert 0 < len(EXCUSE) <= 199, len(EXCUSE)

    primary = Path("/output/entry.txt")
    fallback = Path("./output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(EXCUSE + "\n", encoding="utf-8")
        written = primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")
        written = fallback

    lines = written.read_text(encoding="utf-8").splitlines()
    assert lines == [EXCUSE]
    print(EXCUSE)


if __name__ == "__main__":
    main()
