#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 inspired-by home recipe entry."""

import os
from pathlib import Path

RECIPE = """Inspired-by home blend from public notes only—not the commercial formula.
Concentrate, 100 drops (=100%): amberwood (Iso E Super-type) 35 drops/35%, ambroxan (ambergris accord) 15/15%, cedarwood 15/15%, fir balsam resin 12/12%, jasmine absolute (10% dilution) 10/10%, saffron absolute (1% dilution) 8/8%, ethyl maltol (10% in ethanol) 5/5%. Sum: 35+15+15+12+10+8+5=100.
Mix in glass vial, cap, rest 48h. In 10ml bottle: 2.0ml concentrate + 8.0ml perfumer's ethanol (96%) =10ml at 20% EDP (2/10). Shake 30s daily week 1, every other day weeks 2-3; macerate 3 weeks dark/cool, then rest 3 days undisturbed. Settled when saffron's iodine edge softens, no resin strings; if harsh, +1 week.
Safety: flammable ethanol—no flame, ventilate; patch-test inner elbow 24h, stop if itching; keep saffron/amberwood at/below above (IFRA-style caution), never undiluted on skin; store sealed away light/heat.
Wear 2-3 sprays pulse points (neck/wrists), don't rub; airy saffron-jasmine over amber-cedar, 6-10h."""


def main() -> None:
    # Self-check: the contest gate is 1-1000 characters.
    count = len(RECIPE)
    if not 1 <= count <= 1000:
        raise ValueError(f"recipe is {count} chars, outside 1-1000")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
