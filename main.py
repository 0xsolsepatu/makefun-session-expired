#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line -- the expired-session notice, rewritten as
funny and as painful as possible -- to /output/entry.txt, and prints
the same line to stdout.

Entry for make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.
"""

import os

LINE = (
    "Your session expired. I held the door open for eleven minutes, "
    "then forgot your face, your name, and your unsaved work. "
    "Log in again, stranger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
