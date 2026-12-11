#!/usr/bin/env python3
"""Baccarat Rouge 540 — home recipe (inspired-by blend).

Writes a short DIY recipe that recreates the Baccarat Rouge 540 scent
at home from its public notes, to /output/entry.txt.
"""

import os

RECIPE = """Baccarat Rouge 540 - home recipe (inspired-by, not the commercial formula)

CONCENTRATE - 40 drops (about 2 ml). Materials from a perfumery supplier (e.g. Perfumer's Apprentice). Mix in a 10 ml amber bottle, base first, then heart, then top:
BASE - cedarwood Virginia 5 drops, fir balsam absolute 4, oakmoss absolute 10% 2, ambergris tincture 3% 2 (or ambrette seed oil), sugar-cane accord (ethyl maltol 10%) 3.
HEART - amberwood 8 drops, ambroxan 10% 6.
TOP - saffron infusion 10% 4 drops, jasmine absolute 10% 6.
Swirl, cap, rest 2 weeks in the dark.

DILUTE - add 8 ml perfumer's alcohol (190 proof) to the 2 ml concentrate: 10 ml eau de parfum at 20%. Shake gently, macerate 2 more weeks (4 weeks total).

WEAR & STORE - 1-2 sprays on pulse points; start with one, it is strong. Settled when the alcohol sharpness is gone and the scent smells round, sweet-woody and airy, lasting 8+ hours. Store upright, cool, dark; use within 12 months. Patch-test first; oakmoss stays low - IFRA-restricted."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
