#!/usr/bin/env python3
"""Two Drops Left - passive-aggressive coffee machine note."""
import os
from pathlib import Path

OPENING = "Thank you to whoever left exactly two drops"
MIDDLE = "just enough coffee to prove the pot works, not enough to drink"
CLOSING = "The refill button is the big one, for future reference."
LINE = f"{OPENING} — {MIDDLE}. {CLOSING}"

def compose_note():
    """Return the note, validated to the 1-180 character limit."""
    note = LINE.strip()
    assert 1 <= len(note) <= 180, len(note)
    return note


def write_entry(note):
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(note, encoding="utf-8")
    return target


def main():
    write_entry(compose_note())

if __name__ == "__main__":
    main()
