#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
Voice: the guilty alarm clock itself — it rang only in its head,
panicked, and snoozed itself, having finally learned from 400
mornings of being swatted.
"""

import os

LINE = (
    "I rang at 7:00 in my head, panicked, and snoozed myself — "
    "after 400 mornings of you swatting me, I finally learned."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE
assert LINE.startswith("I rang"), "alarm clock's own voice"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
