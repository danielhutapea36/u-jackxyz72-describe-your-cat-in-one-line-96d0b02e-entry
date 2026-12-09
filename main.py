#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes one line (at most 200 characters) describing the cat to
/output/entry.txt, exactly as the bounty requires. The line is a fixed,
deterministic string: the same output on every run, byte for byte.

The cat: a printer-rival. He treats the household printer as a rival cat —
stares it down, slaps it once, and walks off the moment it surrenders a
warm page. One exact behaviour, one unmistakable cat.
"""

import os
import sys

CAT_LINE = (
    "He treats the printer like a rival cat: stares it down, slaps it once, "
    "and leaves when it finally surrenders a warm page."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_problems(text):
    """Return a list of gate failures for a candidate entry text."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only white space")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    return problems


def output_dir():
    """The directory the entry text goes to (/output, else ./output)."""
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("probe")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return os.path.join(os.getcwd(), "output")


def write_entry():
    """Validate the line against the gate, then write it to entry.txt."""
    problems = gate_problems(CAT_LINE)
    if problems:
        for problem in problems:
            print("gate FAIL: %s" % problem, file=sys.stderr)
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CAT_LINE)
    print("wrote %s (%d chars)" % (path, len(CAT_LINE)))
    return 0


def self_test():
    """Self-test the gate and the writer; exit 0 only if all cases pass."""
    cases = [
        ("valid line", CAT_LINE, []),
        ("empty", "", ["entry is empty", "entry is only white space"]),
        ("white space only", "   ", ["entry is only white space"]),
        ("too long", "x" * 201, ["entry is 201 characters, over the 200-character limit"]),
        ("exactly 200", "y" * 200, []),
        ("two lines", "one\ntwo", ["entry is not a single line"]),
        ("carriage return", "one\rtwo", ["entry is not a single line"]),
        ("leading space kept", " one line", []),
        ("one char", "!", []),
        ("unicode cat", "He naps on the warm printer — rival defeated.", []),
        ("trailing period", CAT_LINE + ".", []),
        # A line that is exactly at the limit except for a newline is still
        # two lines, not a valid 200-character entry.
        ("200th char is newline", "y" * 199 + "\n", ["entry is not a single line"]),
        # A trailing space is part of the line and stays valid: the gate
        # counts characters, it does not trim the entry.
        ("trailing space kept", CAT_LINE + " ", []),
    ]
    failures = 0
    for name, text, expected in cases:
        got = gate_problems(text)
        if got != expected:
            print("self-test FAIL %s: got %r, want %r" % (name, got, expected))
            failures += 1
        else:
            print("self-test ok: %s" % name)
    # Writer round-trip: write, read back, compare bytes.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(CAT_LINE)
        with open(path, "rb") as fh:
            raw = fh.read()
        if raw != CAT_LINE.encode("utf-8"):
            print("self-test FAIL: round-trip bytes differ")
            failures += 1
        else:
            print("self-test ok: round-trip bytes identical (%d bytes)" % len(raw))
    print("self-test: %d/%d passed" % (len(cases) + 1 - failures, len(cases) + 1))
    return 1 if failures else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        sys.exit(self_test())
    if len(sys.argv) > 1 and sys.argv[1] == "--print":
        # Dry run: show the line and its gate verdict without writing.
        problems = gate_problems(CAT_LINE)
        if problems:
            for problem in problems:
                print("gate FAIL: %s" % problem, file=sys.stderr)
            sys.exit(1)
        print(CAT_LINE)
        print("gate ok: %d chars" % len(CAT_LINE), file=sys.stderr)
        sys.exit(0)
    sys.exit(write_entry())
