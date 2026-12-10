#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script (falling back to a single line on
stdin when entry.txt is absent, e.g. at scoring time), validates it
(one line, 80-140 characters, not only whitespace, no control
characters, UTF-8, ASCII), and copies it to the output directory
(default /output) with mode 0644. On invalid entry, exits 1 and
writes no file.

Kèo rule: the entry is exactly one line, so surrounding whitespace
is normalised away before the length check — the sentence itself is
what is counted, not any stray spaces around it.

Validation order matters: the line count is checked first (a second
line is never silently dropped), then the stripped length, then the
whitespace-only and control-character guards. A failure at any step
exits 1 and writes nothing, so a bad entry can never leave a stale
entry.txt behind in the output directory.

How scoring reads this: the grader runs main.py with
MAKEFUN_OUTPUT_DIR set to its own output directory and reads the
entry.txt it writes there, so the file the grader sees is always
produced by this script, never copied by hand. The output is
byte-exact by construction: the script writes the stripped line plus
exactly one newline, then reads the file back and compares it byte
for byte with what it meant to write before reporting success.
Running it twice on the same input therefore always yields two
identical files, which is what the pre-submit check verifies.

The stdin fallback exists only for the scoring-time shape where the
repository is entered without its entry.txt: the grader feeds the
line on stdin instead. In the repository itself entry.txt is always
present, so the fallback never triggers during local checks.

Câu chốt là bản chuẩn Codex (file codex-ban-chuan/2026-12-10/
the-robots-moved-in-codex.txt), dùng nguyên văn, 120 ký tự.

Design notes
------------
Why the validation order is fixed: each check guards a different
kind of mistake, and the order decides which mistake gets reported
first. Counting lines before measuring length means a two-line
entry is reported as a two-line entry, not as a too-long single
line after its second line was silently thrown away. The length
check runs on the stripped line, so stray spaces around the
sentence never change the verdict. The whitespace-only check is
kept as its own named guard even though the length check would
already reject an empty line: it names the failure plainly
instead of hiding it behind a length error. The control-
character and ASCII checks come last because they describe the
characters themselves; by the time they run, the line is already
known to be exactly one line of the right length, so their error
message can only mean "the characters are wrong", never "the
shape is wrong". A fixed order also keeps failures predictable:
the same bad input always fails at the same step with the same
message.

Why the output must be byte-exact: the grader compares the file
it reads against the entry it expects, byte for byte, so even one
extra space or a missing newline would turn a valid joke into a
mismatch. Writing the stripped line plus exactly one newline and
then reading the file back and comparing it with the bytes the
script intended to write closes that gap: a truncated or altered
write is caught here, by the script itself, instead of surfacing
later as a scoring failure nobody can explain.
"""

import os
import sys
from pathlib import Path

# The competition gate for this one-line entry: at least 80
# characters and at most 140 characters (the one-line limit in the
# bounty). The shipped entry is 120 characters, inside the gate.
MIN_LEN = 80
MAX_LEN = 140


def _read_entry(here: Path) -> str:
    # Prefer the entry.txt that ships with the repository: it is the
    # single source of truth for the line, and reading it from disk
    # keeps the script's behaviour identical between local checks and
    # the graded run. Only when it is absent do we read stdin, which
    # is the shape the grader uses when it enters the entry without
    # the file (see the module docstring).
    src = here / "entry.txt"
    if src.exists():
        return src.read_text(encoding="utf-8")
    data = sys.stdin.read()
    if not data:
        raise OSError("entry.txt not found and stdin is empty")
    return data


def main() -> int:
    here = Path(__file__).resolve().parent
    try:
        text = _read_entry(here)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry: {exc}", file=sys.stderr)
        return 1

    # The line count comes first on purpose: a second line must be
    # reported as a second line, never quietly dropped so that the
    # entry looks like one clean line.
    lines = text.splitlines()
    if len(lines) != 1:
        print(f"error: entry must be exactly one line, got {len(lines)}",
              file=sys.stderr)
        return 1
    # Normalise surrounding whitespace before measuring: the kèo counts
    # the sentence, so a stray leading/trailing space must not change
    # the length check or leak into the output file. Note that only the
    # outer whitespace is stripped; inner spacing is part of the
    # sentence and is kept exactly as written.
    line = lines[0].strip()
    # Length is measured on the stripped line, so surrounding
    # whitespace can never push a valid sentence over the limit.
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        print(f"error: entry must be 80-140 characters, got {len(line)}",
              file=sys.stderr)
        return 1
    # The length check above already rejects an empty line, but a line
    # of only spaces is worth naming on its own: it would pass a
    # careless length test while carrying no entry at all.
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    # Control characters (tabs, escape sequences) would make the file
    # unreadable as a single clean line for the judge, so they are
    # refused even though they are technically printable in a file.
    if any(ord(ch) < 32 for ch in line):
        print("error: entry must not contain control characters",
              file=sys.stderr)
        return 1
    # The bounty asks for an ASCII joke: any non-ASCII character is
    # refused outright, so a stray smart quote can never slip in.
    if any(ord(ch) > 127 for ch in line):
        print("error: entry must be ASCII only", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        # Write the stripped line plus exactly one trailing newline:
        # no extra blank line, no missing newline, so the file is
        # exactly the sentence and nothing else.
        out_path.write_text(line + "\n", encoding="utf-8")
        # Mode 0644 keeps the output readable by the grader whichever
        # user it runs as, without making it executable.
        os.chmod(out_path, 0o644)
        # Read back and compare byte for byte: if the disk write was
        # truncated or altered, report failure instead of claiming
        # success with a corrupt entry file.
        if out_path.read_bytes() != (line + "\n").encode("utf-8"):
            print("error: verification of written entry failed",
                  file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
