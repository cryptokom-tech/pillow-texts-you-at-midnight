#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — entry writer (stdlib only)."""
import os
import sys

ENTRY = "You fluff me, you punch me, you fold me in half, and then you tell your friends you slept like a baby."
OUT_PATH = "/output/entry.txt"
MAX_LEN = 140


def validate(line):
    """Return an error string, or None when the line is a valid entry."""
    if not line:
        return "entry is empty"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if any(ord(ch) < 32 for ch in line):
        return "entry contains a control character"
    if len(line) > MAX_LEN:
        return "entry is over %d chars" % MAX_LEN
    if "\n" in line or "\r" in line:
        return "entry contains a newline or carriage return"
    if not line.endswith("."):
        return "entry must end with a period"
    return None


def write_entry(line, path=OUT_PATH):
    """Write the entry line (plus a trailing newline) to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def verify(path, line):
    """Read the file back and confirm it holds exactly the entry line.

    Checks the raw bytes, the exact byte length, and the decoded text,
    so a truncated write, a stray byte, or a wrong encoding all fail.
    """
    expected = (line + "\n").encode("utf-8")
    with open(path, "rb") as fh:
        raw = fh.read()
    if len(raw) != len(expected):
        return False
    if raw != expected:
        return False
    return raw.decode("utf-8").rstrip("\n") == line


def main():
    err = validate(ENTRY)
    if err:
        print("invalid entry: %s" % err, file=sys.stderr)
        return 1
    path = write_entry(ENTRY)
    if not verify(path, ENTRY):
        print("verify failed: %s does not match the entry" % path, file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
