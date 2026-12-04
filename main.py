#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one line (1-240 chars, single line) to /output/entry.txt:
a lawful, step-by-step plan for turning $25 into more money within 7 days.
Python 3 standard library only.
"""

import os

LINE = (
    "Monday spend $25 on 10 phone chargers at $2.50 each from a thrift shop, "
    "test and list them at $8 each on Marketplace by Tuesday; if none sell by "
    "Thursday, cut to $5 or 2-for-$9 to bank $50-$80 by Sunday, else flip $5 "
    "thrift books at $12."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Gate limit from the kit rules: entry must be 1-240 chars.
MAX_CHARS = 240


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "written file does not match the line"
    assert "\n" not in written, "written file must be a single line"
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
