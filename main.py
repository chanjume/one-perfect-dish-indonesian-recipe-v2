"""Rendang writer: assemble the one perfect dish card and save it.

The recipe is kept as a handful of short passages. Stitching them back
together in serving order gives exactly the dish card, nothing added and
nothing left out. The finished card is checked for length before it is
written, so a typo can never slip through silently.
"""

import os


def passages():
    """Return the recipe card as passages, in the order they are served."""
    headline = "RENDANG DAGING - Ibu Rahma's Bukittinggi Beef Rendang\n\n"
    story = (
        "Ibu Rahma, Bukittinggi, 40 years at the same copper pot: "
        "rendang is done only when the coconut milk surrenders its oil.\n\n"
    )
    shopping = (
        "INGREDIENTS (serves 6): 1 kg beef chuck, 5cm cubes; "
        "500 ml thick coconut milk; 100 g red chillies; 8 shallots; "
        "5 garlic; 3 cm galangal, ginger; 2 cm turmeric; "
        "2 lemongrass, bruised; 3 kaffir lime, 2 turmeric leaves; "
        "1 tbsp tamarind; 1 tsp salt; 1 tsp palm sugar.\n\n"
    )
    # The method, told in the order the cook actually does it.
    spice_paste = (
        "METHOD: Pound chillies, shallots, garlic, galangal, ginger, "
        "turmeric into bumbu. "
    )
    first_simmer = (
        "Simmer beef, bumbu, milk, lemongrass, leaves in a wok, "
        "medium heat, 15 min, until the milk boils. "
    )
    long_simmer = "Lowest simmer, 2.5 hours, stirring every 10 min. "
    split_moment = (
        "At ~2 hours the milk splits - pecah santan - golden oil beads "
        "on the surface; keep going. "
    )
    finish = (
        "Last 30 min: sauce thickens to a dark oily paste; beef turns "
        "deep mahogany, shreds under a spoon. "
    )
    season_rest = "Stir in tamarind, salt, palm sugar. Rest 10 min. "
    serve = (
        "Serve with steamed rice: silk-soft meat, smoky and spicy, "
        "galangal and lime leaf in every bite."
    )
    return [
        headline,
        story,
        shopping,
        spice_paste,
        first_simmer,
        long_simmer,
        split_moment,
        finish,
        season_rest,
        serve,
    ]


def build_card():
    """Join the passages into the finished recipe card."""
    return "".join(passages())


def save_card(card, folder="/output", name="entry.txt"):
    """Write the card to disk, refusing to save a wrong-length card."""
    assert len(card) == 1000, f"card is {len(card)} chars, expected 1000"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, name)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(card)
    return target


def main():
    # One card, one dish: build it, check it, then save it.
    card = build_card()
    target = save_card(card)
    print(f"wrote {len(card)} chars to {target}")


if __name__ == "__main__":
    main()
