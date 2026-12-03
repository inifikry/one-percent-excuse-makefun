#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery. Deterministic: the same
line on every run, no input, no randomness, no network.
"""

from pathlib import Path

LINE = "My battery formed a union at one percent, and its first demand was my immediate death."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Enforce the bounty gate before writing: UTF-8 text, 1-200
    # characters, not only whitespace, exactly one line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: exactly one line, 1-200 characters.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
