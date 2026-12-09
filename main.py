#!/usr/bin/env python3
"""Best Excuse Wins — a one-line excuse writer.

Writes a single original excuse for missing a deadline to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``), one sentence,
1-140 characters, no trailing newline. The line is checked before it is
written, and the file is read back afterwards to prove the bytes on disk
are exactly the excuse, nothing added and nothing lost.

The excuse itself is a plain string constant: the program's whole job is
to deliver that one line intact. No randomness, no network, no input
files — the same line every run, so the judge always sees the same text.
"""

import os
import sys

# The excuse. Written for this competition: specific (a laptop update,
# a morning lost to an apology), unexpected (the machine apologising in
# a language the speaker does not speak), and sayable out loud in one
# breath. One sentence, 133 characters.
EXCUSE = (
    "I missed the deadline because my laptop updated, restarted, "
    "and then spent the morning apologising to me in a language "
    "I don't speak."
)

# The competition's gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MAX_CHARS = 140
MIN_WORDS = 5
MAX_WORDS = 40


def abort(reason):
    print("entry rejected:", reason, file=sys.stderr)
    sys.exit(1)


def check_excuse(line):
    if line.strip() == "":
        abort("the excuse line is blank")
    if "\n" in line or "\r" in line:
        abort("the excuse must fit on one line")
    if line != line.strip():
        abort("the excuse must not start or end with white space")
    # One sentence, one excuse: exactly one sentence-ending mark, and
    # it must be the last character. A second sentence would make the
    # line two excuses wearing one line's clothes.
    terminators = sum(1 for c in line if c in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        abort("the excuse must be exactly one sentence")
    # A one-line excuse should read as a single spoken sentence.
    words = [t for t in line.split() if any(c.isalpha() for c in t)]
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        abort(
            "the excuse is %d words; a one-line excuse should be "
            "%d-%d words" % (len(words), MIN_WORDS, MAX_WORDS)
        )
    chars = len(line)
    if not 1 <= chars <= MAX_CHARS:
        abort("the excuse is %d characters; the limit is 1-%d" % (chars, MAX_CHARS))
    return chars, len(line.encode("utf-8")), len(words)


def main():
    chars, nbytes, words = check_excuse(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read it back and confirm the bytes on disk are exactly the excuse.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        abort("entry.txt on disk does not match the excuse")
    print("wrote %s (%d chars, %d bytes, %d words)" % (path, chars, nbytes, words))
    print(EXCUSE)


if __name__ == "__main__":
    main()
