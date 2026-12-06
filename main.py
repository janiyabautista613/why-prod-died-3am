#!/usr/bin/env python3
"""Why Prod Died at 3 AM: the one-liner.

Writes a single line (<= 280 chars) explaining why production fell over
at 3 AM to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
SPDX-License-Identifier: MIT
"""

import os

LINE = (
    "At 2:55 AM someone merged a 'quick fix' no one reviewed, "
    "it wiped the only database credential in prod, and by 3 AM "
    "the pager was the only thing in the company still awake."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
