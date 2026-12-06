#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging, Ibu Rahma's Bukittinggi beef rendang.

Writes the single perfect Indonesian recipe to /output/entry.txt.
Standard library only; no network, no third-party packages.
"""
import os

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

# The recipe, in three parts: title, story, then ingredients and method.
HEAD = "RENDANG DAGING - Ibu Rahma's Bukittinggi Beef Rendang\n\n"
STORY = (
    "Ibu Rahma, Bukittinggi, 40 years at the same copper pot: rendang is "
    "done only when the coconut milk surrenders its oil.\n\n"
)
BODY = (
    "INGREDIENTS (serves 6): 1 kg beef chuck, 5cm cubes; 500 ml thick "
    "coconut milk; 100 g red chillies; 8 shallots; 5 garlic; 3 cm galangal, "
    "ginger; 2 cm turmeric; 2 lemongrass, bruised; 3 kaffir lime, 2 turmeric "
    "leaves; 1 tbsp tamarind; 1 tsp salt; 1 tsp palm sugar.\n\n"
    "METHOD: Pound chillies, shallots, garlic, galangal, ginger, turmeric "
    "into bumbu. Simmer beef, bumbu, milk, lemongrass, leaves in a wok, "
    "medium heat, 15 min, until the milk boils. Lowest simmer, 2.5 hours, "
    "stirring every 10 min. At ~2 hours the milk splits - pecah santan - "
    "golden oil beads on the surface; keep going. Last 30 min: sauce "
    "thickens to a dark oily paste; beef turns deep mahogany, shreds under "
    "a spoon. Stir in tamarind, salt, palm sugar. Rest 10 min. Serve with "
    "steamed rice: silk-soft meat, smoky and spicy, galangal and lime leaf "
    "in every bite."
)


def build_recipe():
    text = HEAD + STORY + BODY
    if len(text) != 1000:
        raise SystemExit("recipe must be exactly 1000 characters, got %d" % len(text))
    return text


def save_note():
    os.makedirs(OUT_DIR, exist_ok=True)
    recipe = build_recipe()
    # The gate allows 1-1000 characters; this entry uses the full 1000.
    assert "pecah santan" in recipe and "mahogany" in recipe
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print("wrote %s (%d characters)" % (OUT_PATH, len(recipe)))


if __name__ == "__main__":
    save_note()
