#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes one brutally honest sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set), then guards
the sealed gate: the file must be UTF-8 text of 1 to 200
characters, not only whitespace, a single line, and it is verified
by reading the file back byte-for-byte.
"""

import os
import sys

ENTRY = (
    "Most meetings are just emails nobody wanted to read, "
    "read aloud to people who still won't listen."
)

MAX_CHARS = 200


def gate_ok(text):
    """Check the sealed gate conditions on the entry text.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    whitespace. This entry is one sentence, so it must also be a
    single line with no newline anywhere, including at the end.
    """
    if not isinstance(text, str):
        return False, "entry is not text"
    if not 1 <= len(text) <= MAX_CHARS:
        return False, "length %d outside 1..%d" % (len(text), MAX_CHARS)
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry is not a single line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not UTF-8"
    return True, ""


def main():
    ok, why = gate_ok(ENTRY)
    if not ok:
        print("gate failed: %s" % why, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        print("verify failed: file differs from entry", file=sys.stderr)
        return 1
    # The read-back is the gate itself: re-check what is on disk,
    # so a stray newline or encoding slip fails here, not on the site.
    ok, why = gate_ok(written.decode("utf-8"))
    if not ok:
        print("verify failed: written file fails gate: %s" % why,
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
