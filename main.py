#!/usr/bin/env python3
"""Entry program for the funniest CAPTCHA one-liner bounty.

Stdlib only. The CAPTCHA challenge speaks one line to the human who
must prove they are not a robot: suspicious, a little drunk on its
tiny bit of power, and fake-polite about it. The gate is 1 to 200
characters, so the program checks the length and writes the line to
/output/entry.txt with no trailing newline, which keeps the file's
character count exactly equal to the line's.
"""

import os
import os.path

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

LINE = "Please select every square with a traffic light. I already know the answer — I just enjoy watching you prove you are not me."


def build_entry():
    line = LINE.strip()
    size = len(line)
    if size < 1 or size > 200:
        raise SystemExit("line is %d chars, gate is 1-200" % size)
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    return line


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    line = build_entry()
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    print("wrote %s (%d chars)" % (OUT_PATH, len(line)))


if __name__ == "__main__":
    main()
