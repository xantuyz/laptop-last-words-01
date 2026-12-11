"""Laptop's Last Words — make.fun entry.

Writes a single one-line joke, the last words of a dying laptop,
to ``entry.txt``.

Usage:
    python3 main.py [output_dir]

Deterministic: the output is a fixed constant, byte-identical on every
run. Stdlib only, no network, no randomness.
"""

import os
import sys

LINE = "I held 1% for three hours. You're welcome."

assert 1 <= len(LINE) <= 120, "line must be 1-120 chars"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert LINE == LINE.strip(), "no leading/trailing whitespace"


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    # Read-back verification: the file on disk must be exactly the
    # line, 1-120 chars, one line, or the run fails loudly.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "read-back mismatch"
    text = written.decode("utf-8")
    assert 1 <= len(text) <= 120, "read-back length out of range"
    assert text.strip(), "read-back must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "read-back must be one line"
    assert text == text.strip(), "read-back has leading/trailing whitespace"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
