#!/usr/bin/env python3
"""Print one original one-sentence noodle upgrade for the make.fun bounty
'One Packet, One Genius Upgrade' (u-bryanphan-one-packet-one-genius-upgrade-2ed9c040).
"""

import os
import sys

ENTRY = (
    "A spoonful of chili crisp and a drizzle of sesame oil turns the broth "
    "smoky, fiery, and dangerously slurpable."
)


MAX_CHARS = 180


def validate(entry):
    """Gate validation for the brief: one line, at most 180 chars,
    no leading/trailing whitespace. Returns an error string or None."""
    if not entry:
        return "entry is empty"
    if entry != entry.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if len(entry) > MAX_CHARS:
        return "entry is %d characters, over the 180-character limit" % len(entry)
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("error: invalid entry: %s" % error, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
