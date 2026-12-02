#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the chosen recipe text to /output/entry.txt (UTF-8, under 1000 chars).
The recipe is a complete classic banana cake built on one pound (454 g) each
of flour, butter, sugar, eggs and very ripe bananas, with every amount in
pounds and grams, mixing and baking steps with times and temperatures, two
variation ideas and three fail-proof tips.
"""

import os

RECIPE = """One-Pound Banana Cake. 1 lb (454 g) each: plain flour, butter, muscovado sugar, eggs (about 8), very ripe bananas. Plus 2 tsp (10 g) baking powder, 1 tsp (5 g) bicarb, 1 tsp (5 g) salt, 1 tbsp (15 ml) vanilla.
1. Heat oven to 175\u00b0C (350\u00b0F). Line a 23\u00d733 cm (9\u00d713 in) tin.
2. Melt butter until nutty brown, 3\u20134 min; cool 5 min.
3. Whisk sugar, eggs and vanilla 2 min, then whisk in the brown butter.
4. Mash bananas with a fork until smooth; stir in.
5. Fold in sifted flour, baking powder, bicarb and salt until just mixed.
6. Bake 50\u201360 min until crackly-topped; a skewer comes out clean and the top springs back.
Variations: swirl in \u00bd cup (120 g) sour cream for a tangy tender crumb; or top with sliced banana and demerara before baking for a sticky lid.
Tips: MOIST \u2014 brown butter adds toffee richness that reads as moist, never dry. EVEN RISE \u2014 let the butter cool first, or hot butter deflates the eggs. BANANA FLAVOUR \u2014 use bananas with skins nearly black; pale bananas bake up bland."""

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
