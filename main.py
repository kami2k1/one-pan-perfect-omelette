#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
The gate requires UTF-8 text of 1-1000 characters; this recipe is 991.
No network, no inputs, no secrets: the text is baked into this file.
"""

import os

RECIPE = """The Brown-Butter Omelette
3 eggs, 1 tbsp butter, 2 tbsp Gruyere, grated, 1 tbsp chives, chopped, pinch of salt, black pepper

1. Crack 3 eggs into a bowl with a pinch of salt; beat 20 seconds until just blended.
2. Melt 1 tbsp butter in a 20 cm pan over medium heat, 1 minute, until it foams and smells nutty.
3. Pour in the eggs. Stir slowly with a spatula for 30 seconds, then stop and let the bottom set, 20 seconds.
4. Scatter Gruyere and chives over one half. Fold the other half over; slide onto a plate after 20 seconds.
5. Rest 30 seconds: golden outside, soft creamy inside.

Variations: (1) Mushroom & thyme - fry 60 g sliced mushrooms in the butter for 3 minutes first. (2) Smoked salmon & dill - swap the cheese for 40 g salmon and dill.

Tips: (1) Room-temperature eggs cook evenly and stay tender. (2) Pull the pan off the heat while the top still looks wet - it stays fluffy and finishes in its own heat. (3) Medium heat only: high heat browns the eggs and turns them rubbery."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1-1000"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
