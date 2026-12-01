#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one line, a brutally honest changelog entry for an everyday habit,
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The entry (84 characters, 86 bytes, no trailing newline):

    v2.3.0 — Rehearsed "good, thanks, you?" four times. Answered my own question, twice.

Deterministic, no network, no randomness: every run writes byte-identical
output. An import-time gate enforces the competition gate (1-160 characters,
one line, not only whitespace, no control characters), and the write is
verified by reading the file back and comparing it to the entry.
"""

import hashlib
import os
import sys

ENTRY = 'v2.3.0 \u2014 Rehearsed "good, thanks, you?" four times. Answered my own question, twice.'

# Pinned sha256 of ENTRY encoded as UTF-8 (84 chars, 86 bytes). A tampered
# copy of this file that changes ENTRY fails the write-back check below.
EXPECTED_SHA256 = "fb0b444fef3513e26855d684f04884dc8b742d995e86cc972c07106ea3cb0458"

MAX_CHARS = 160


def _gate(text):
    """Enforce the sealed scorer's gate: 1-160 chars, one line, not blank,
    no control characters."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\t",):
            raise ValueError("entry contains a control character: U+%04X" % ord(ch))
    return text


def main():
    entry = _gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Write-back verification: the bytes on disk must be exactly the entry,
    # and their sha256 digest must match the pinned digest. A tampered copy
    # of this file (or a tampered entry.txt) raises and exits non-zero.
    with open(path, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise OSError("write-back mismatch: entry.txt does not match the entry")
    digest = hashlib.sha256(read_back).hexdigest()
    if digest != EXPECTED_SHA256:
        raise OSError("write-back digest mismatch: got %s, expected %s" % (digest, EXPECTED_SHA256))
    sys.stdout.write("wrote %d bytes to %s\n" % (len(data), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
