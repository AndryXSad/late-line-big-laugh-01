"""Late Line, Big Laugh — make.fun entry (program/v1 harness).

Writes a single one-line excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The line was chosen from the candidates scored in DESIGN.md against the
house judge's brief: on-subject first, then a sharp twist that lands inside
the line itself, freshness, tight wording, and a straight-faced delivery a
boss might actually hear.
"""

import os
import sys

ENTRY = "I left on time; my car chose today to discover it identifies as a pedestrian."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != ENTRY:
        print("entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 140:
        print("entry length out of range: %d" % len(written), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
