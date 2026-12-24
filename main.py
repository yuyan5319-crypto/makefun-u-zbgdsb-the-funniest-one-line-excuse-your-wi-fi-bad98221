#!/usr/bin/env python3
"""Write one deadpan excuse from a Wi-Fi router that dropped a call.

The joke treats the router as a mail server with a spam filter: the
call's corporate filler trips the filter, and the router calmly
quarantines not the message but the remaining minutes of the caller.
"""

import os
import re
import sys

EXCUSE = (
    'Your call tripped my spam filter at the third "circling back", '
    "so I quarantined the remaining 47 minutes of you."
)

MAX_CHARS = 160
SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def check(line):
    """Hold the line to the gate: one sentence, 1-160 chars, one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no padding or double spaces")
    endings = SENTENCE_END.findall(line)
    if len(endings) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(endings)}")
    return line


def main():
    line = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read back what the judge will see and re-check it byte for byte.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != line:
        raise ValueError("written entry does not match the checked line")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
