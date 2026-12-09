#!/usr/bin/env python3
"""Out-of-Office One-Liner -- a dad, a bike, and the bandages.

The line: a father is out until Monday teaching his son to ride a bike.
The first sentence sets a real auto-reply (away, back Monday, doing
something specific); the second sentence is the turn -- the kid has the
balance, the dad has the bandages. Warm (a parent with a child, both
present in one small scene), dry (self-deprecating, no meanness, nothing
strained), and a voice that belongs to one person, not a template: no
hammock, no houseplant, no coffee, no "recharging". Two short sentences,
90 characters, readable at a glance on a phone.

Usage: python3 main.py [--out PATH]
Writes the line (plus a trailing newline) to /output/entry.txt by
default, or to --out when given. Prints the line to stdout.
Deterministic: same bytes on every run; the output sha256 is pinned
below and self-checked on every run.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "Out until Monday, teaching my son to ride a bike. "
    "He has the balance; I have the bandages."
)

# sha256 of the exact bytes written to the output file (line + newline).
ENTRY_SHA256 = "1d4e7e3216a3126ae896ac12b4c354ee15187576a7236e22f8d039abb8f6d9a6"


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out", default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if len(ENTRY) > 120:
        print(f"entry is {len(ENTRY)} chars, over the 120-char gate", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    data = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if ENTRY_SHA256 != "PLACEHOLDER" and digest != ENTRY_SHA256:
        print(f"sha256 mismatch: got {digest}", file=sys.stderr)
        return 1

    parent = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(parent, exist_ok=True)
    with open(args.out, "wb") as fh:
        fh.write(data)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
