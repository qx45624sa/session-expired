#!/usr/bin/env python3
"""Writes one line: the session-expired notice, rewritten to hurt."""

import os

LINE = "Your session has expired \u2014 your account ghosted you mid-sentence. Please log in again."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Self-check: exactly one line, 1-199 characters.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE + "\n", "output must be the line plus one trailing newline"
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert text.count("\n") == 1, "output must be exactly one line"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert len(text.encode("utf-8")) < 199, "line must stay under 199 bytes too"


if __name__ == "__main__":
    main()
