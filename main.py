#!/usr/bin/env python3
"""Write a one-line excuse for calling in sick to /output/entry.txt."""

import os

LINE = (
    "I can't come in: my goldfish died, I promised his widow I'd help "
    "raise the fry, and they only nap if I hum the company hold music."
)


def main() -> None:
    text = LINE + "\n"
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "line must be a single line"
    assert len(text) <= 158, f"entry too long: {len(text)} chars"

    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
