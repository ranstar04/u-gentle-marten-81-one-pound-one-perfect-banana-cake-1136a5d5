"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
Standard library only. The recipe is capped at 1000 characters by the
bounty gate, so every line has to earn its place.
"""

import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
Buttery, tender crumb, caramelised edges, banana aroma fills the kitchen.

1 LB (454 G) EACH: plain flour; soft butter; caster sugar; 9 medium eggs, beaten; 4 black-skinned bananas, mashed. Plus 1 tsp baking powder, bicarb, vanilla, pinch of salt.

METHOD: Heat oven 170C (325F). Line a 23 cm loaf tin. Cream butter and sugar 4 min till pale. Beat in eggs, then vanilla. Stir in bananas. Sift in flour, baking powder, bicarb, salt; fold until no dry streaks show. Bake 60-70 min until golden; a skewer comes out clean. Cool 10 min in the tin, then onto a rack.

VARIATIONS: 1) Chocolate swirl: swap 60 g flour for cocoa, add choc chips. 2) Tropical crunch: fold in 80 g pecans and 60 g coconut, top with banana chips.

TIPS: 1) Moist crumb: black-skinned bananas keep the crumb damp for days. 2) Even rise: weigh all, cream butter fully, no peeking before 50 min. 3) Banana flavour: mash, never blend, the bananas; lumps and salt make the banana taste louder.
"""


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the harness default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not (1 <= len(RECIPE) <= 1000):
        raise SystemExit(f"recipe is {len(RECIPE)} characters, must be 1-1000")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
