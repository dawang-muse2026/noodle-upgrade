#!/usr/bin/env python3
"""Print one original one-sentence noodle upgrade for the make.fun bounty
'One Packet, One Genius Upgrade' (u-bryanphan-one-packet-one-genius-upgrade-2ed9c040).
"""

import sys

ENTRY = (
    "Crack an egg into the simmering broth and swirl it into silky ribbons "
    "— suddenly cheap noodles turn rich, golden, and unmistakably restaurant-made."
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
    print(ENTRY)


if __name__ == "__main__":
    main()
