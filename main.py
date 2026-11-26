#!/usr/bin/env python3
"""The Comment Above the Code — make.fun one-liner entry.

Writes a single comment line (at most 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints
the same line to stdout.
"""

import os

ENTRY = "// I added this sleep(2) at 3am. It fixed the race condition. I have no idea why. Neither will you."


def main():
    if not ENTRY.strip() or len(ENTRY) > 200:
        raise SystemExit("entry must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # The gate counts characters, so the file must hold the entry plus
    # exactly one trailing newline — no platform line-ending surprises.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
