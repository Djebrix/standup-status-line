"""Standup Status: The AI Agent One-Liner.

Writes a single AI agent standup status line to entry.txt.
Deterministic, stdlib only, no network, no secrets.
"""

import os

LINE = (
    "Shipped: 214 tests, zero flakes. "
    "Working on: the 'quick win' ticket, day four. "
    "Blocked: the human who keeps renaming it mid-sprint."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
