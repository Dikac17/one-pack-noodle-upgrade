#!/usr/bin/env python3
"""Write one upgraded instant-noodle recipe to entry.txt.

Stdlib only. The recipe text is assembled from fixed parts, validated
against the bounty gate (UTF-8, 1-1000 chars, not whitespace-only, and
all required elements present), then written deterministically.
"""

import os
import re
import sys


TITLE = "SMOKY MISO-BUTTER RAMEN"

BROTH_BOOST = (
    "Broth boost: 1 tbsp white miso, 15g butter, 1 tsp sesame oil, "
    "1 tsp chilli crisp, juice of 1/2 lime, stirred into the sachet."
)

INGREDIENTS = (
    "You need: 1 pack instant noodles; 80g chicken thigh; 60g mushrooms; "
    "40g spinach; 1 egg; topping: 1 tbsp crispy garlic, 2 spring onions, "
    "1 tsp sesame seeds."
)

STEPS = [
    "Boil 500ml water over high heat. Add the egg; boil 6 1/2 min, "
    "lift into cold water.",
    "Add noodles and chicken to the water; cook 2 min over medium-high, "
    "then mushrooms and spinach for 1 min more.",
    "Turn heat to low; stir in the sachet and broth boost until glossy, "
    "then the lime. Don't boil miso hard.",
    "Pour into a warm bowl; halve the egg on top, scatter garlic, "
    "spring onions and sesame.",
]

VARIATIONS = (
    "Variations: swap the chicken for 100g prawns; or swap miso for "
    "1 tbsp peanut butter for a peanut-lime bowl."
)

TIPS = (
    "Tips: 1) Cook noodles 30 seconds short — they finish in the hot "
    "broth. 2) Taste first; miso is salty, so hold back some sachet. "
    "3) Warm the bowl first, or the butter sets."
)


def build_recipe() -> str:
    numbered = "\n".join(
        f"{i}. {step}" for i, step in enumerate(STEPS, start=1)
    )
    parts = [TITLE, BROTH_BOOST, INGREDIENTS, numbered, VARIATIONS, TIPS]
    return "\n\n".join(parts)


# (needle, human-readable label) — every one must appear in the text.
REQUIRED = [
    ("1 pack", "one single pack of noodles"),
    ("miso", "broth boost (miso)"),
    ("15g butter", "broth boost amount (butter)"),
    ("chilli crisp", "broth boost heat"),
    ("80g", "protein amount"),
    ("60g", "vegetable amount (mushrooms)"),
    ("40g", "vegetable amount (spinach)"),
    ("egg", "egg"),
    ("6 1/2 min", "egg cooking time"),
    ("topping", "topping"),
    ("high heat", "high heat step"),
    ("medium-high", "medium-high heat step"),
    ("low", "low heat step"),
    ("1 min", "timed step"),
    ("prawns", "first variation"),
    ("peanut butter", "second variation"),
    ("1)", "tip 1"),
    ("2)", "tip 2"),
    ("3)", "tip 3"),
]


def validate(text: str) -> list[str]:
    problems: list[str] = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not encodable as UTF-8: {exc}")
    if not 1 <= len(text) <= 1000:
        problems.append(f"length {len(text)} chars, must be 1-1000")
    if not text.strip():
        problems.append("text is only whitespace")
    lowered = text.lower()
    for needle, label in REQUIRED:
        if needle.lower() not in lowered:
            problems.append(f"missing required element: {label}")
    steps_found = len(re.findall(r"(?m)^[1-9]\. ", text))
    if steps_found < 4:
        problems.append(f"only {steps_found} numbered steps, need at least 4")
    return problems


def main() -> int:
    text = build_recipe()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"validation failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
