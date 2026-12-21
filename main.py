#!/usr/bin/env python3
"""Write Grandpa's one-line text to entry.txt.

Grandpa is replying to his bank's fraud alert as if it were a
person: yes, the $4.19 of bananas at 6:02 a.m. really was him, he
lives dangerously now, and the ice cream is melting while the card
stays frozen.
"""

import os

LINE = (
    "Dear bank, yes that was me buying $4.19 of bananas at 6:02 a.m. "
    "I live dangerously now. Please unfreeze the card, the ice cream "
    "is melting. - Grandpa"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
