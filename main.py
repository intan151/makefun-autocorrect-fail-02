#!/usr/bin/env python3
"""Funniest Autocorrect Fail.

Writes one line — a hilarious autocorrect fail — to
/output/entry.txt (or ./output/entry.txt when run locally).

Deterministic: the same entry on every run. Stdlib only, no network,
no randomness, no input files.

The joke: asking the boss for a raise, but autocorrect turns the raise
into a raisin — a plausible one-word slip (raise -> raisin) that lands
on first read, with the boss left wondering why his employee is
negotiating over dried fruit.
"""

import os
from pathlib import Path

ENTRY = (
    "I asked my boss for a raise, but autocorrect asked him "
    "for a raisin instead."
)


def self_check(entry: str) -> None:
    """Gate: mirror of the sealed scorer — 1..199 chars, UTF-8, one line,
    not only whitespace, no leading/trailing space."""
    assert isinstance(entry, str)
    entry.encode("utf-8")  # must be valid UTF-8 text
    assert 1 <= len(entry) <= 199, f"entry length {len(entry)} outside 1..199"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have leading/trailing space"


def main() -> None:
    self_check(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if not out_dir.is_dir():
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read back: the file on disk must be exactly the entry, nothing else.
    assert out_path.read_text(encoding="utf-8") == ENTRY, \
        "entry.txt does not match the entry"
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
