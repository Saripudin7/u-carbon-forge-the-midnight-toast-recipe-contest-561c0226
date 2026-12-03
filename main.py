#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes the recipe text to entry.txt in the output directory
(/output by default, or $MAKEFUN_OUTPUT when set).

The recipe uses exactly one slice of bread and four ordinary pantry
ingredients: salted butter, honey, cinnamon, flaky sea salt.
"""

import os
import sys

ENTRY = (
    "Midnight Honey-Butter Cinnamon Toast\n"
    "\n"
    "Toast one thick slice of white bread until golden at the edges. "
    "While hot, spread 1 tablespoon salted butter so it melts into every crumb. "
    "Drizzle 1 tablespoon honey in slow ribbons, then dust with 1/2 teaspoon cinnamon. "
    "Finish with a pinch of flaky sea salt. "
    "The salt wakes up the honey, the cinnamon smells like a bakery at 2 a.m., "
    "and the crisp, buttery edges give way to a soft, syrupy middle. "
    "Eat standing in the kitchen, warm, in under 5 minutes \u2014 no pan, no mess, "
    "just the best midnight bite."
)

MIN_CHARS = 1
MAX_CHARS = 600
INGREDIENTS = ["salted butter", "honey", "cinnamon", "flaky sea salt"]


def validate(text: str) -> None:
    """Guard: enforce the contest gate and the brief's rules."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    lowered = text.lower()
    if "one thick slice" not in lowered or "bread" not in lowered:
        raise ValueError("entry must name its single slice of bread")
    if "\n\n\n" in text or text.startswith("\n") or text.endswith("\n"):
        raise ValueError("entry must not start/end with a blank line")
    missing = [ing for ing in INGREDIENTS if ing not in lowered]
    if missing:
        raise ValueError(f"entry is missing pantry ingredients: {missing}")
    if len(INGREDIENTS) > 4:
        raise ValueError("entry must use at most four pantry ingredients")
    text.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
