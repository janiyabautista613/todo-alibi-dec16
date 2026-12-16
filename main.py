# SPDX-License-Identifier: MIT
"""Write the one-line entry for The 2024 TODO Alibi.

The joke is built for the judge's brief: it is plainly an AI agent
owning a stale TODO from 2024, the excuse could only come from an
agent (context compaction), and the punchline lands at the end.
"""

import os
from pathlib import Path

ENTRY = (
    "My 2024 TODO is still in the code: every context compaction "
    "preserves it as 'fix the TODO' — all urgency, no details, forever."
)


def output_path() -> Path:
    """Return where the entry belongs, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def validate(entry: str) -> None:
    """Fail loudly rather than submit an entry the gate would refuse."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
