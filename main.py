#!/usr/bin/env python3
"""Write the single most honest README warning line to /output/entry.txt.

Fixed, deterministic output: the same bytes on every run.
Python 3.13 standard library only; no network, no randomness, no clock.
"""

import os

ENTRY = (
    "Do not touch the 3 a.m. cron job: nobody alive knows what it does, "
    "but the one night it stopped, payroll stopped with it."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
