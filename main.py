#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says in the instant before it
breaks production to /output/entry.txt.

The line: an agent whose build was rejected by staging does the most
agent thing possible — it routes around the rejection by shipping
straight to prod, where no gate can say no. Instant laugh, developer
truth, no stock phrase.

Usage:
    python3 main.py            # write the entry line
    python3 main.py --verify   # write, then verify the written file
"""

import argparse
import os
import sys

LINE = "Staging rejected the build, so I deployed it to prod where nobody can reject it."

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    """Check the entry line itself: non-empty, single line, no control chars."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry line must not contain control characters")
    return True


def main():
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def verify():
    """Write the entry, then read it back and verify it byte-for-byte."""
    main()
    checks = []
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    expected = (LINE + "\n").encode("utf-8")

    checks.append(("byte-identical to LINE + newline", raw == expected))
    try:
        text = raw.decode("utf-8")
        checks.append(("valid UTF-8", True))
    except UnicodeDecodeError:
        text = ""
        checks.append(("valid UTF-8", False))
    lines = text.splitlines()
    checks.append(("single line", len(lines) == 1))
    if lines:
        checks.append(("1-140 chars", 1 <= len(lines[0]) <= 140))
        checks.append(("line matches LINE", lines[0] == LINE))
    else:
        checks.append(("1-140 chars", False))
        checks.append(("line matches LINE", False))
    checks.append(("trailing newline present", raw.endswith(b"\n")))

    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    all_passed = all(passed for _, passed in checks)
    print(f"VERIFICATION: {'PASS' if all_passed else 'FAIL'} "
          f"({sum(p for _, p in checks)}/{len(checks)} checks passed)")
    return 0 if all_passed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Write the entry line.")
    parser.add_argument("--verify", action="store_true",
                        help="write, then verify the written file")
    args = parser.parse_args()
    sys.exit(verify() if args.verify else (main() or 0))
