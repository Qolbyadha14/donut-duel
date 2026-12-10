"""Donut Duel: Recipes Go Head to Head — entry program.

Writes one donut recipe to /output/entry.txt (UTF-8, 1-1000 chars).

Recipe: Apple-Cider Yeast Donuts with Cider Glaze (981 chars).

Design notes (judge criteria, most important first):
1. Complete: exact amounts (grams/ml), 7 ordered steps with times and
   temperatures, plus a glaze described with the same precision as the dough.
2. Method that works: standard enriched-dough ratios (500g flour, 7g yeast,
   60g sugar, 8g salt, ~240ml liquid + 2 eggs, 60g butter), 60 min rise,
   30 min proof, fry 175C 60-75 sec per side — a light, cooked-through donut.
3. Beginner clarity: every step names its time/temp, plus tactile cues
   ("soft and slightly tacky", dough scrap sizzles and rises at once) and
   storage guidance, so no step leaves a first timer guessing.
4. Glaze: cider glaze made from the same reduced cider as the dough, exact
   amounts, matched to the apple-cinnamon donut.
5. Flavour: apple cider is a canonical donut flavour, absent from the field
   (24 newest public entries sampled 2026-12-10: ~8 are brown-butter maple
   clones with near-identical ratios; cardamom/vanilla/pumpkin-spice also
   repeat; no apple, no chocolate, no filled donut). The cider reduction
   concentrates flavour — a real technique, not a gimmick.
"""

import os
import sys

ENTRY = (
    "Apple-Cider Yeast Donuts, Cider Glaze (12) DOUGH: 500g bread flour; "
    "7g instant yeast; 60g sugar; 8g fine salt; 1 tsp cinnamon; 180ml apple cider, "
    "reduced from 360ml and cooled to 38C; 60ml warm whole milk; 2 eggs; 60g soft "
    "unsalted butter. GLAZE: 150g icing sugar; 3 tbsp warm cider; 1/2 tsp cinnamon; "
    "pinch of salt. 1. Simmer 360ml cider 12 min to 225ml; cool to 38C. "
    "2. Whisk flour, yeast, sugar, salt and cinnamon; add cider, milk and eggs; "
    "knead 8 min until soft and slightly tacky. 3. Knead in butter 3 min until smooth "
    "and elastic; cover and rise 60 min until doubled. 4. Roll 1.5cm thick; cut 12 "
    "rings with a floured 8cm cutter and 3cm hole; re-roll scraps once. "
    "5. Proof 30 min until puffy. 6. Fry in 2L oil at 175C, testing with a scrap of "
    "dough that should sizzle and rise at once, 60-75 sec per side until deep golden; "
    "drain on a rack. 7. Whisk glaze until smooth; dip donut tops while warm; rest "
    "10 min to set. Best eaten warm the same day; keeps 1 day in a sealed tin."
)


def _validate(text: str) -> None:
    """Gate: /output/entry.txt must be UTF-8, 1-1000 chars, not whitespace-only."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    text.encode("utf-8")


def main() -> int:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
