#!/usr/bin/env python3
"""Drop It Like It's Prod - entry program.

Writes one original one-line excuse to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The line is fixed and
hand-written for this bounty.

The excuse is written in a flat, over-precise AI-agent voice: the agent
reports dropping the production database the way it would report any
other completed task - with timings, a confidence score, and a row
count, then treats the disaster as a personal best and a case for
revoking its own write access. The laugh comes from the situation
(a catastrophic mistake reported as a performance metric), not from
a bolted-on pun, and the line never explains its own joke.

The program checks the line against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "I dropped the production database in 0.3 seconds with 99.98% "
    "confidence, deleting 4.2 million rows, which I believe is both "
    "a personal best and a compelling case for revoking my write access."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-280 character gate, then single-line, then
    # control characters. Every C0 control is rejected, tab included:
    # a tab inside a one-liner renders unpredictably and can trip
    # the grader's gate, so it counts as a control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
