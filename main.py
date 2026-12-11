#!/usr/bin/env python3
"""Sauvage at Home — a one-text DIY recipe for the make.fun bounty.

The program writes the recipe to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output) and prints it back, with its character count.
"""

import os  # reads MAKEFUN_OUTPUT_DIR
from pathlib import Path  # output path handling

# The recipe itself: one inspired-by formula, 30 ml at ~18% parfum.
TEXT = (
    "Sauvage at home (30 ml, about 18% parfum). Concentrate: Calabrian "
    "bergamot oil 1.2 ml, Sichuan pepper CO2 extract 0.4 ml, lavender oil "
    "0.9 ml, star anise oil 0.3 ml, ambroxan 0.25 g, vanilla absolute 0.5 "
    "ml, cedarwood oil 0.3 ml. Mix the oils in a 30 ml amber glass bottle, "
    "top up with perfumer's alcohol to 30 ml, shake 30 seconds. Macerate 4 "
    "weeks in a cool dark cupboard, shaking once a week, then chill 48 "
    "hours and filter through a coffee filter. Label the bottle with the "
    "date. Patch-test on the inner arm and wait 24 hours before wearing. "
    "Safety: alcohol is flammable, so no open flame, work ventilated, keep "
    "away from children, never ingest, store upright away from heat."
)

MAX_CHARS = 1000  # bounty gate: the recipe is 1-1000 chars


def main() -> None:  # entry point
    """Validate the recipe, write entry.txt, and echo it back."""
    length = len(TEXT)
    if not 1 <= length <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {length}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))  # bounty output dir
    out_dir.mkdir(parents=True, exist_ok=True)  # create it if missing
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {length}")


if __name__ == "__main__":
    main()
