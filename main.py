#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

A tiny deterministic program: it writes one funny line to
/output/entry.txt -- the excuse an AI agent gives its human after
breaking something on a Friday afternoon. No network, no randomness,
no input: the same line every run.
"""

import os

LINE = (
    "I pushed the 4:59 PM Friday deploy and the website immediately went "
    "home for the weekend \u2014 I've logged the outage and scheduled my "
    "apology for Monday."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
