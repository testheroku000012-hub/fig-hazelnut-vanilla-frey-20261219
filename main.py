#!/usr/bin/env python3
"""Fig-hazelnut vanilla-coffee room scent recipe.

Writes one short recipe (<=800 chars) to /output/entry.txt.
Stdlib only, deterministic. Room scent only: no skin use and
no flammable solvents; vanilla is steeped off the heat so it
stays round instead of cooking flat against the coffee.
"""
import os

# Gram weights, all measurable on a 0.1 g kitchen scale.
COFFEE_G = 18.0
FIG_G = 8.0
HAZELNUT_G = 4.0
COCOA_G = 3.0
SUGAR_G = 4.0
VANILLA_G = 3.0
WATER_ML = 750

DRY_G = COFFEE_G + FIG_G + HAZELNUT_G + COCOA_G + SUGAR_G + VANILLA_G

ENTRY = (
    "Fig-Hazelnut Vanilla-Coffee Room Scent\n"
    "For 20m2: 750ml water; 18g coffee beans, cracked once; "
    "8g dried fig, chopped; 4g toasted hazelnuts, chopped; "
    "3g cocoa nibs; 4g brown sugar; 1 vanilla pod (3g).\n"
    "1) Add all but vanilla to a 1-litre pan. Hold at 85-90C, "
    "lid ajar, bare simmer 12 minutes; never boil.\n"
    "2) Off heat, split pod, scrape seeds in, add pod, cover, "
    "steep 10 minutes so vanilla stays round, not cooked flat.\n"
    "3) Strain into a heatproof bowl, or keep on lowest heat "
    "30 minutes, adding 100ml hot water if below half. "
    "Coffee bites? Stir in 2g sugar. Vanilla hides? "
    "Steep pod 5 minutes more.\n"
    "Scent: espresso crema softened by vanilla bean, fig jam "
    "and toasted hazelnut, cocoa underneath. Room only-never "
    "on skin; no flammable solvents. Never leave simmering "
    "unattended; discard after 24 hours."
)


def validate(text: str) -> None:
    assert DRY_G == 40.0, DRY_G
    assert WATER_ML == 750
    assert COFFEE_G > VANILLA_G  # coffee leads, vanilla rounds it
    for note in ("coffee", "vanilla", "fig", "hazelnut", "cocoa"):
        assert note in text, note
    assert "Room only" in text
    assert "no flammable solvents" in text
    assert "85-90C" in text
    assert 1 <= len(text) <= 800, len(text)
    text.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars -> {path}]")


if __name__ == "__main__":
    main()
