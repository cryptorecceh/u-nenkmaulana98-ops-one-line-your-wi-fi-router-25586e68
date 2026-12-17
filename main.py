#!/usr/bin/env python3
"""Wi-Fi router confession entry: writes one line to entry.txt."""
import os
import sys

LINE = (
    "I die at 11:47 because that's when your ex checks if you're "
    "still awake, and she pays better than you: she unplugs me "
    "gently. Also, she says hi."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 280:
        raise ValueError("entry exceeds 280 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
