#!/usr/bin/env python3
"""make.fun entry: The Funniest Lazy One-Liner.

Writes one original one-liner about being lazy to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINE = "I don't procrastinate \u2014 I just give my chores time to miss me."


def main() -> None:
    # In-code gate: the sealed scorer requires 1-200 chars, one line,
    # non-whitespace, and the line must be a joke about being lazy.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    assert "procrastinate" in LINE.lower(), "line must be about laziness"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
