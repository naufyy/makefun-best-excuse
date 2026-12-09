#!/usr/bin/env python3
"""Write the winning one-line excuse for a missed deadline to /output/entry.txt."""
from pathlib import Path

ENTRY = "I emailed the draft to myself to be safe, then spent two hours locked out of the only account that had it."
# Gate: one sentence, 1-140 chars (here 106 chars).

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
