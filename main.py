"""The honest excuse — one line, no varnish.

Writes entry.txt to MAKEFUN_OUTPUT_DIR (or /output when unset).
Gate allows up to 280 characters.
"""

import os
from pathlib import Path

CONFESSION = (
    "I spent Tuesday polishing the easy 90% to perfection and "
    "Wednesday avoiding the hard 10% like it owed me money — "
    "that's the whole delay."
)


def deliver() -> Path:
    assert len(CONFESSION) <= 280
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    entry = destination / "entry.txt"
    entry.write_text(CONFESSION, encoding="utf-8")
    return entry


if __name__ == "__main__":
    print(deliver())
