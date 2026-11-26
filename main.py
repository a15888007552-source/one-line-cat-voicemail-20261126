#!/usr/bin/env python3
"""Write the cat's voicemail greeting to entry.txt.

One line, at most 120 characters: the message a cat would leave on
its voicemail. The cat is out, it is busy knocking things off tables,
and it expects a treat in exchange for a callback.
"""

from pathlib import Path
import os

GREETING = (
    "You've reached the cat. I'm out knocking things off tables. "
    "Leave a treat after the beep."
)


def entry_path() -> Path:
    """Where the entry goes: MAKEFUN_OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_greeting(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(GREETING, encoding="utf-8")
    # One voicemail greeting, written exactly as the cat dictated it.
    # Second revision: confirmed the cat sounds unbothered, not apologetic.


if __name__ == "__main__":
    write_greeting(entry_path())
