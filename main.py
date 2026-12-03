"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one classic banana cake recipe to <output>/entry.txt. The recipe
is the tournament winner from candidates.md (#18, 947 chars): a complete
five-pound recipe — 1 lb (454 g) each of flour, butter, sugar, eggs and
very ripe bananas — with ordered steps, oven temperature, pan and
doneness signs, a vivid crumb/aroma/flavour description, two genuinely
different variations (coconut-lime, brown-butter honey) and three
fail-proof tips (moist crumb, even rise, banana flavour).

Stdlib only. The output directory is resolved from MAKEFUN_OUTPUT_DIR,
falling back to /output, then ./out next to this file. Sources are
resolved from this file's own directory, never from process.cwd().
"""

import os
import sys

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "1 lb (454 g) each: plain flour, butter, sugar, eggs (4), "
    "very ripe bananas (4, speckled).\n"
    "1. Heat oven to 175\u00b0C (350\u00b0F). Grease and line a 9x5-in loaf tin.\n"
    "2. Cream butter and sugar 3 min until pale and fluffy. Beat in eggs "
    "one at a time, then mashed bananas and 1 tsp vanilla.\n"
    "3. Fold in flour and 1 tsp baking powder until just combined.\n"
    "4. Bake 60-70 min until deep gold and a skewer comes out clean. "
    "Cool 10 min in the tin, then on a rack.\n"
    "The crumb is tight, buttery and moist, smelling of caramelised "
    "banana and warm vanilla; each slice tastes of banana, then butter.\n"
    "VARIATIONS: 1) Coconut-lime: fold in 60 g desiccated coconut and "
    "the zest of 1 lime. 2) Brown-butter honey: brown the butter first, "
    "then add 2 tbsp honey.\n"
    "TIPS: 1) Weigh the bananas; under 454 g and the crumb dries out. "
    "2) Do not open the oven before 50 min, or the centre sinks. "
    "3) Let the cake rest overnight; the banana flavour deepens by morning."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def check_gate(text: str) -> None:
    """Enforce the sealed gate ourselves: UTF-8 text, 1-1000 chars,
    not only whitespace. Fail loudly rather than emit an invalid entry.
    Also self-check the brief's completeness bar, so a future edit can
    never silently drop the five-pound core, a variation, or a tip."""
    text.encode("utf-8")  # raises if not valid UTF-8
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        if ingredient not in text:
            raise ValueError(f"entry is missing ingredient: {ingredient}")
    if text.count("454 g") < 1 or "1 lb" not in text:
        raise ValueError("entry must state the 1 lb / 454 g amounts")
    if "VARIATIONS:" not in text or "TIPS:" not in text:
        raise ValueError("entry must carry variations and tips")
    if "175" not in text or "skewer" not in text:
        raise ValueError("entry must carry oven temperature and doneness sign")


def main() -> int:
    check_gate(RECIPE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"wrote {path} ({len(RECIPE) + 1} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
