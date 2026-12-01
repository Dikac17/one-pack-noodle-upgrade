#!/usr/bin/env python3
"""Entry program for "One Pack, One Seriously Upgraded Bowl" (make.fun).

Python 3.13, standard library only. Writes one complete recipe that
upgrades a single pack of instant noodles to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), then validates it: UTF-8 text, 1-1000
characters, not only whitespace, and holding every element the bounty
requires (broth boost with exact amounts, protein, vegetables, egg,
toppings, timed steps with heat levels, two variations, three tips).
"""

import os
import sys

RECIPE = """Miso-Butter Ramen -- one pack instant noodles, upgraded.

BROTH BOOST: 1 tbsp white miso (15 g), 10 g butter, 1 tsp sesame oil, 1 tsp vinegar, 1 tsp chilli crisp.
PROTEIN: 100 g chicken thigh, sliced. VEG: 60 g mushrooms, 40 g spinach, 2 spring onions. EGG: 1 egg, 6.5 min, jammy. TOPPING: 1 tsp sesame seeds.
1. Egg: cover with cold water, boil on high 6.5 min, chill, peel.
2. Boil 500 ml water on high heat; add noodles and sachet, cook 2 min.
3. On medium heat, add chicken and mushrooms; simmer 2 min until white through.
4. Stir in the broth boost 30 sec until glossy. Off heat, fold in spinach.
5. Serve in a warm bowl; egg halved on top, sesame and spring onions over.

VARIATIONS: (1) Spicy peanut: peanut butter for butter, plus lime. (2) Breakfast ramen: 60 g ham instead of chicken; crack egg into broth, last 3 min.
TIPS: (1) Noodles 30 sec short -- they finish in the broth, stay springy. (2) Warm the bowl; broth stays hot. (3) Miso goes in off the boil, so it stays bright."""

# Markers every required element must show up as, checked before writing.
REQUIRED_MARKERS = (
    "one pack",
    "BROTH BOOST",
    "miso",
    "PROTEIN",
    "chicken",
    "VEG",
    "mushrooms",
    "spinach",
    "EGG",
    "6.5 min",
    "TOPPING",
    "sesame",
    "high heat",
    "medium heat",
    "500 ml",
    "VARIATIONS",
    "TIPS",
)


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    text = RECIPE.strip() + "\n"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        fail("recipe is not valid UTF-8 text")
    if not 1 <= len(text) <= 1000:
        fail("recipe is %d characters (gate needs 1-1000)" % len(text))
    if not text.strip():
        fail("recipe is only whitespace")
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        fail("recipe is missing required element(s): " + ", ".join(missing))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
