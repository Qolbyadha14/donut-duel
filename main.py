"""Donut Duel: Recipes Go Head to Head — entry program.

Writes one donut recipe to /output/entry.txt (UTF-8, 1-1000 chars).

Recipe: Chocolate-Espresso Yeast Donuts with Coffee Glaze.

Design notes (judge criteria, most important first):
1. Complete: exact amounts (grams/ml), 7 ordered steps with times and
   temperatures, plus a glaze described with the same precision as the dough.
2. Method that works: the proven enriched-dough skeleton from v1 (500g
   flour, 7g yeast, 60g butter, 60 min rise, 30 min proof, fry 175C
   60-75 sec per side), adjusted for cocoa: milk raised 240ml to 260ml
   because cocoa absorbs liquid, and a fry cue that works on dark dough
   (springy when pressed) since colour cannot be judged. Espresso
   powder in the dough deepens the chocolate — a real baker's trick.
3. Beginner clarity: every step names its time/temp, plus tactile cues
   ("soft and slightly tacky", "springs back when pressed") and storage
   guidance, so no step leaves a first timer guessing.
4. Glaze: coffee glaze made from real strong espresso, exact amounts,
   matched to the mocha donut, plus chopped dark chocolate on top.
5. Flavour: chocolate-espresso is a canonical, indulgent pairing, absent
   from the field (24 newest public entries sampled 2026-12-10: ~8 are
   brown-butter maple clones with near-identical ratios; no chocolate at
   all). v1's apple-cider angle, also canonical and absent, scored only
   50.2% (mid-field, #1361/2675), so v2 switches flavour rather than
   polishing the same recipe.
"""

import os
import sys

ENTRY = (
    "Chocolate-Espresso Yeast Donuts, Coffee Glaze (12) DOUGH: 500g bread flour; "
    "40g Dutch-process cocoa; 2 tsp instant espresso powder; 7g instant yeast; "
    "70g sugar; 8g fine salt; 260ml warm whole milk; 2 eggs; 1 tsp vanilla extract; "
    "60g soft unsalted butter. GLAZE: 150g icing sugar; 45ml strong hot espresso; "
    "1 tsp vanilla extract; pinch of salt; 2 tbsp chopped dark chocolate. "
    "1. Whisk flour, cocoa, espresso powder, yeast, sugar and salt; warm milk to 38C. "
    "2. Add milk, eggs and vanilla; knead 9 min until soft and slightly tacky. "
    "3. Knead in butter 3 min until smooth and elastic; cover and rise 60 min until doubled. "
    "4. Roll 1.5cm thick; cut 12 rings with a floured 8cm cutter and 3cm hole; "
    "re-roll scraps once. 5. Proof 30 min until puffy. 6. Fry in 2L oil at 175C, "
    "60-75 sec per side until springy when pressed; drain on a rack. "
    "7. Whisk glaze until smooth; dip donut tops while warm; sprinkle "
    "chopped dark chocolate; rest 10 min to set. Eat warm the same day; "
    "keeps 1 day in a sealed tin."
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
