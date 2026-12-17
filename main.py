#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes one short, funny line — the out-of-office auto-reply a cat sets
up while its owner is away on vacation — to ``$OUTPUT_PATH`` if set,
else ``$MAKEFUN_OUTPUT_DIR/entry.txt``, else ``/output/entry.txt``.

Python 3.13, standard library only. The line is validated against the
gate before it is written (UTF-8 text of 1 to 200 characters, not only
white space, exactly one line), written atomically, then read back and
re-validated byte-for-byte.
"""

import os
import sys
import tempfile

LINE = (
    "Out of office: my human is on vacation, so I, the cat, have "
    "promoted myself to management, cancelled all meetings, and will "
    "review your email after my third nap — from on top of it."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Reject anything the gate would refuse, before writing."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # The gate reads UTF-8; make sure the line round-trips as UTF-8.
    line.encode("utf-8").decode("utf-8")


def output_path() -> str:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    target = output_path()
    out_dir = os.path.dirname(os.path.abspath(target))
    os.makedirs(out_dir, exist_ok=True)

    # Atomic write: temp file in the same directory, then replace.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.replace(tmp, target)
        # The grader may read outputs as another user: mkstemp made the
        # temp file 0600, so make the final file world-readable.
        os.chmod(target, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

    # Read back and verify exactly what was written, gate included.
    with open(target, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: read-back verification failed", file=sys.stderr)
        return 1
    try:
        validate(written)
    except ValueError as exc:
        print(f"error: written entry fails the gate: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
