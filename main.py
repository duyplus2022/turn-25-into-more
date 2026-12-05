#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes exactly one file, /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
containing a single 225-character line: a concrete, checkable window-cleaning
plan for turning $25 into ~$395 net in a week. Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Buy $14 squeegee/cloths, $6 soap, $5 flyers; Monday AM pitch strip-mall "
    "shops $20 window cleans (3/day x 7d = $420 gross, ~$395 net); if shops "
    "pass by Day 2, pivot the same kit to $35 home exterior window cleans "
    "door-to-door."
)


def main() -> None:
    # The gate allows 1-240 chars; the line is exactly 225. Fail loudly
    # instead of writing a bad entry if the text ever drifts.
    assert len(ENTRY) == 225, f"entry is {len(ENTRY)} chars, expected 225"
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # newline="" so no platform ever translates the text or appends one.
    with target.open("w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
