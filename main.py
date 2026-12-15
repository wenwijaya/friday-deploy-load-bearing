#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner about a Friday production deploy to
entry.txt in the output directory (140 characters at most, one line).
"""

import os
from pathlib import Path

# The joke in one beat: a late-Friday ship gives the bug the whole
# weekend to settle into production, until removing it stops being a
# rollback and starts being construction work.
LINE = (
    "Ship to prod Friday at 5 p.m. and the bug gets all weekend to "
    "become load-bearing; Monday's rollback needs a structural engineer."
)


def checked_line() -> str:
    """Return the entry only if it fits the one-line, 140-character gate."""
    line = " ".join(LINE.split())
    if not line or len(line) > 139 or "\n" in line:
        raise ValueError("entry must be one non-empty line within the cap")
    return line


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = checked_line() + "\n"
    (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
