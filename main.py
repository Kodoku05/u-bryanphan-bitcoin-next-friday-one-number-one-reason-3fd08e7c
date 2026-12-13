#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one checkable price call to /output/entry.txt.
The call: $49,180, driven by a +$571M spot-ETF inflow week
absorbing supply above the $46,409 weekly decider level.
"""

import os

ENTRY = (
    "Bitcoin $49,180 next Friday: a +$571M spot-ETF inflow week "
    "keeps absorbing supply above the $46,409 weekly decider."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
