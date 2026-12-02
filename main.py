#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes one original game pitch line (132 characters) to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os
import shutil
import sys

LINE = (
    "In GRAVEYARD SHIFT, you run a café for ghosts who pay in memories "
    "— serve the wrong dish and a spirit forgets why it ever loved you."
)

MAX_CHARS = 140


def clear_contents(directory):
    """Remove only the contents of directory, never the directory itself.

    The grader may run this with a root-owned output directory inside a
    sticky parent, so deleting the directory itself would fail with EPERM.
    Clearing is best-effort: a stale item this user cannot remove (e.g. a
    directory owned by someone else) is left in place and the run goes on,
    because only entry.txt itself has to be written fresh.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        try:
            if os.path.islink(path) or os.path.isfile(path):
                os.unlink(path)
            elif os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
        except OSError:
            continue


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"gate fail: line is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: line is only whitespace", file=sys.stderr)
        return 1

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    with open(target, "rb") as fh:
        raw = fh.read()
    if raw != text.encode("utf-8"):
        print("gate fail: read-back differs from written line", file=sys.stderr)
        return 1
    decoded = raw.decode("utf-8")
    if not (1 <= len(decoded) <= MAX_CHARS) or not decoded.strip():
        print("gate fail: read-back fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
