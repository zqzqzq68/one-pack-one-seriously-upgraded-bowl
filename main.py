#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
The text is the whole entry: exact amounts for the broth boost, protein,
vegetables, egg and toppings, timed cooking steps, two variations, and
three tips for a bowl that stays rich, balanced and not soggy.

Deterministic: the same recipe text is written on every run, byte for byte.
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
"""

import os

RECIPE = (
    "MISO-BUTTER BOWL — one pack (80 g) instant noodles, sachet in.\n"
    "Broth boost: 1 tbsp white miso, 10 g butter, 1 tbsp black vinegar, "
    "1 tsp chilli crisp, 1 tsp sesame oil, 1 clove garlic grated.\n"
    "Protein: 80 g frozen prawns. Veg: 50 g frozen peas, 2 spring onions "
    "sliced. Egg: 1 large. Toppings: 1 tsp sesame seeds, extra chilli crisp.\n"
    "1 Boil 500 ml water; egg in, 6.5 min, ice water 2 min, peel.\n"
    "2 Same water, rolling boil: noodles + sachet, 2.5 min.\n"
    "3 Off heat, stir in miso, butter, vinegar, chilli crisp, sesame oil, "
    "garlic; add prawns, peas, onion whites. Lid on 2 min, until prawns pink.\n"
    "4 Noodles in a warm bowl, broth over, egg halved cut-side up, seeds, "
    "greens, more chilli crisp. Eat at once.\n"
    "Variations: Veggie — 80 g mushrooms for prawns, fried in butter 3 min. "
    "Peanut-lime — peanut butter for butter, half a lime for vinegar.\n"
    "Tips: 1 Only 500 ml water — richer broth. "
    "2 Never boil miso — stir it in off the heat or it turns bitter. "
    "3 Noodles last, eaten first — they go soft in 5 min."
)


def main() -> None:
    text = RECIPE
    # Gate self-check: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
