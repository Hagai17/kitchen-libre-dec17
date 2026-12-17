#!/usr/bin/env python3
"""Kitchen Perfumery entry: an original Libre-inspired DIY perfume recipe.

The recipe below is an original beginner blend built from Libre's public
notes (lavender, mandarin, blackcurrant, petitgrain, orange blossom,
jasmine, musk, vanilla, cedar, ambergris) -- not the proprietary formula.

Amounts are stored as integer tenths of a gram so the arithmetic is exact:
the ten fragrance materials total 4.0 g, the perfumer's alcohol carrier is
16.0 g, and one small bottle therefore holds 20.0 g at 20% fragrance.
Every amount is a multiple of 0.1 g, measurable on a kitchen scale.

Running the program checks the text against the competition gate
(1-800 characters, gram amounts, patch-test note) and writes it to
/output/entry.txt, or to $ENTRY_OUTPUT when that variable is set.
"""

import os
import sys

# (phase, ingredient, tenths of a gram) -- top, heart, base, then carrier.
FORMULA = [
    ("top", "lavender oil", 6),
    ("top", "mandarin oil", 5),
    ("top", "blackcurrant accord", 2),
    ("top", "petitgrain oil", 3),
    ("heart", "orange blossom absolute", 7),
    ("heart", "jasmine absolute", 4),
    ("base", "vanilla absolute", 5),
    ("base", "musk accord", 4),
    ("base", "cedarwood oil", 2),
    ("base", "ambergris accord", 2),
    ("carrier", "perfumer's alcohol", 160),
]

# Libre's public notes the blend must hold to (cedar appears as cedarwood).
REQUIRED_NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla",
    "cedar", "ambergris",
]

RECIPE = """Lavender-Orange Blossom, Libre-Inspired (20 g bottle)
An original beginner blend, not the proprietary formula.
Top: lavender oil 0.6 g, mandarin oil 0.5 g, blackcurrant accord 0.2 g, petitgrain oil 0.3 g.
Heart: orange blossom absolute 0.7 g, jasmine absolute 0.4 g (lavender carries through).
Base: vanilla absolute 0.5 g, musk accord 0.4 g, cedarwood oil 0.2 g, ambergris accord 0.2 g.
Carrier: perfumer's alcohol 16.0 g. Total: 20.0 g (20% fragrance).
Mix: On a 0.1 g scale, add base, heart, then top to a clean glass bottle; swirl, add alcohol, cap and shake 30 seconds.
Macerate: Rest dark and cool 14 days, shaking briefly daily in week one.
Patch test: Dab inside your elbow and wait 24 hours; do not use if redness, itching or burning appears."""


def formula_problems():
    """Check the proportions: totals, concentration, measurability."""
    problems = []
    fragrance = sum(t for phase, _, t in FORMULA if phase != "carrier")
    carrier = sum(t for phase, _, t in FORMULA if phase == "carrier")
    total = fragrance + carrier
    if total != 200:  # 200 tenths = one 20.0 g bottle
        problems.append("bottle totals %.1f g, not 20.0 g" % (total / 10))
    if fragrance * 5 != total:  # fragrance is exactly one fifth: 20%
        problems.append("fragrance is not 20%% of the bottle")
    for phase, name, tenths in FORMULA:
        if tenths <= 0:
            problems.append("%s (%s) has no positive amount" % (name, phase))
        if "%.1f g" % (tenths / 10) not in RECIPE:
            problems.append("%s amount missing from recipe text" % name)
    return problems


def gate_problems(text):
    """Check the competition gate and the judge's must-haves."""
    problems = []
    if not 1 <= len(text) <= 800:
        problems.append("length %d outside 1-800 chars" % len(text))
    if not text.strip():
        problems.append("text is only whitespace")
    if " g" not in text:
        problems.append("no gram amounts found")
    if "Patch test" not in text:
        problems.append("patch-test safety note missing")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            problems.append("Libre note missing: %s" % note)
    return problems


def main():
    problems = formula_problems() + gate_problems(RECIPE)
    if problems:
        for problem in problems:
            print("check failed: " + problem, file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    print("---")
    print("characters: %d (gate 1-800)" % len(RECIPE))
    print("written to: %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
