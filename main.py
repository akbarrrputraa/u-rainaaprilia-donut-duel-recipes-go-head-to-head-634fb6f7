"""Donut Duel entry: writes the recipe text to /output/entry.txt."""

import os

TEXT = """Cardamom-Orange Brioche Donuts (12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g salt, 2 tsp cardamom, zest of 1 orange, 180g milk at 38°C, 2 eggs (100g), 80g soft butter.
Glaze: 200g icing sugar, 60g butter, 45g warm milk, 1 tbsp honey, pinch salt, 30g pistachios.
1. Whisk dry ingredients with zest. Add milk and eggs; mix 3 min to shaggy dough. Cover, rest 10 min.
2. Knead 8 min, adding butter spoonful by spoonful, until smooth and elastic. Cover; rise 60-75 min at 24°C until doubled.
3. Roll on floured surface 1.5cm thick. Cut 8cm rounds, 3cm holes; reroll scraps once. On floured parchment, cover, proof 30-40 min until puffy; a fingertip dent springs back slowly.
4. Heat 5cm oil to 175°C/350°F. Fry 3 at a time, 60-75 sec per side, until deep golden, oil held at 170-180°C. Drain on rack 2 min.
5. Brown glaze butter 3-4 min until amber and nutty. Whisk with sugar, milk, honey, salt to a pourable glaze. Dip warm tops, add pistachios, set 10 min. Eat same day.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
