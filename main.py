#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete recipe for upgrading a single pack of instant
noodles to /output/entry.txt: a miso-butter broth boost, prawns,
peas, a jammy 6.5-minute egg, toasted sesame and chilli crisp,
with exact amounts, timed steps, two variations and three tips.

Deterministic: every run writes identical bytes.
"""

from pathlib import Path

RECIPE = """One Pack, One Seriously Upgraded Bowl
1 pack (80 g) instant noodles, any flavour; keep its seasoning sachet.
Broth boost: 1 tbsp white miso, 10 g butter, 1 tbsp black vinegar, 1 tsp chilli crisp, 1 tsp sesame oil, 1 clove garlic.
Protein & veg: 80 g frozen prawns, 50 g frozen peas, 2 spring onions, sliced.
Egg & toppings: 1 large egg, 1 tsp sesame seeds, extra chilli crisp.
1. Boil 500 ml water; cook the egg 6.5 min, chill, peel and halve.
2. Cook the noodles 2 min in the same water, add prawns and peas, cook 1 min more.
3. Off the heat, whisk in the miso, butter, vinegar, chilli crisp, sesame oil, garlic and sachet.
4. Serve in a warm bowl with the egg, spring onions, sesame seeds and chilli crisp.
Veggie: swap prawns for 80 g frozen edamame, add 1 tsp soy sauce.
Peanut-lime: swap the butter for 1 tbsp peanut butter and lime.
Tips: undercook the noodles so they finish springy; whisk miso in off the heat; taste before salting.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {output} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
