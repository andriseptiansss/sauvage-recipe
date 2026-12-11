#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""
import os
from pathlib import Path

TEXT = (
    "Sauvage at home (30 ml, about 18% parfum). Concentrate: Calabrian bergamot oil 1.2 ml, Sichuan pepper CO2 extract 0.4 ml, lavender oil 0.9 ml, star anise oil 0.3 ml, ambroxan 0.25 g, vanilla absolute 0.5 ml, cedarwood oil 0.3 ml. Mix the oils in a 30 ml amber glass bottle, top up with perfumer's alcohol to 30 ml, shake 30 seconds. Macerate 4 weeks in a cool dark cupboard, shaking once a week, then chill 48 hours and filter through a coffee filter. Label the bottle with the date. Patch-test on the inner arm and wait 24 hours before wearing. Safety: alcohol is flammable, so no open flame, work ventilated, keep away from children, never ingest, store upright away from heat."
)

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
