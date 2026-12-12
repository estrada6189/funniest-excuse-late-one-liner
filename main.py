#!/usr/bin/env python3
"""The funniest one-line excuse for being late.

Writes one line (at most 120 characters) to /output/entry.txt.
"""

import os

LINE = (
    "I got stuck behind a hearse, a wedding, "
    "and a man walking a tortoise — in that order."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gates: one line, 1-120 characters, non-blank.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must contain no newline"
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    # Originality gate: never a generic template excuse.
    assert "traffic was bad" not in LINE.lower(), (
        "line must not be the generic 'traffic was bad' template"
    )
    assert "my alarm didn't go off" not in LINE.lower(), (
        "line must not be the generic alarm template"
    )

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
