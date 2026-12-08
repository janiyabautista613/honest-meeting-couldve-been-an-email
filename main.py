#!/usr/bin/env python3
"""Honest "This Meeting Could've Been an Email" Reply.

Writes one brutally honest one-sentence reply to a pointless
one-hour calendar invite to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

Stdlib only -- the grader image has no Pillow.
"""

import os

LINE = (
    "I declined and sent the email instead \u2014 it took thirty seconds, "
    "and even that felt generous."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
