#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a game character about its player."""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ I swore oaths and slew dragons, then died to a tutorial slime "
    "while he guarded 437 healing potions 'for the final boss' because using "
    "one 'felt wasteful.' Sir, I AM the emergency."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
