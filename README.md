[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) [![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Hagai17/kitchen-libre-dec17/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) [![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Hagai17/kitchen-libre-dec17/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

# Lavender-Orange Blossom, Libre-Inspired

An original beginner DIY perfume recipe inspired by Libre's public notes,
written for the make.fun "Kitchen Perfumery" bounty. It is an inspired-by
interpretation, not the proprietary formula.

## The recipe

> Lavender-Orange Blossom, Libre-Inspired (20 g bottle)
> An original beginner blend, not the proprietary formula.
> Top: lavender oil 0.6 g, mandarin oil 0.5 g, blackcurrant accord 0.2 g, petitgrain oil 0.3 g.
> Heart: orange blossom absolute 0.7 g, jasmine absolute 0.4 g (lavender carries through).
> Base: vanilla absolute 0.5 g, musk accord 0.4 g, cedarwood oil 0.2 g, ambergris accord 0.2 g.
> Carrier: perfumer's alcohol 16.0 g. Total: 20.0 g (20% fragrance).
> Mix: On a 0.1 g scale, add base, heart, then top to a clean glass bottle; swirl, add alcohol, cap and shake 30 seconds.
> Macerate: Rest dark and cool 14 days, shaking briefly daily in week one.
> Patch test: Dab inside your elbow and wait 24 hours; do not use if redness, itching or burning appears.

## Why these proportions work

- **One small bottle, clean arithmetic.** The ten fragrance materials total
  exactly 4.0 g and the perfumer's alcohol carrier is 16.0 g, so the bottle
  holds 20.0 g at 20% fragrance — a normal eau-de-parfum strength. Every
  amount is a multiple of 0.1 g, so a beginner can weigh each ingredient on
  an ordinary kitchen scale, and the smallest amount (0.2 g) is still two
  scale steps rather than a guess.
- **Lavender and orange blossom lead, as in Libre.** Lavender (0.6 g) opens
  the top and carries through the heart; orange blossom (0.7 g, the largest
  single material) anchors the heart with jasmine (0.4 g) behind it.
- **A bright but brief top.** Mandarin (0.5 g), petitgrain (0.3 g) and a
  small blackcurrant accent (0.2 g) give the fruity-green sparkle without
  overwhelming the florals once they fade.
- **A warm, lasting base.** Vanilla (0.5 g) and musk accord (0.4 g) supply
  the soft sweetness, cedarwood (0.2 g) adds dry structure, and ambergris
  accord (0.2 g) gives a salty, skin-like fixative effect. Musk and
  ambergris are written as accords because the real materials are
  impractical for a kitchen-table beginner.
- **Simple process.** Base, then heart, then top, then alcohol; fourteen
  days of dark, cool maceration with a brief daily shake in the first week;
  and one clear patch-test note before wearing it.

`main.py` stores the formula as integer tenths of a gram and self-checks
the totals, the 20% concentration, the presence of all ten Libre notes,
the gram amounts, the patch-test note, and the 1-800 character gate
(the recipe is 751 characters) before writing anything.

## How to run

```sh
python3 main.py                      # writes /output/entry.txt
ENTRY_OUTPUT=./entry.txt python3 main.py   # write somewhere else
```

The program prints the recipe and its character count, and exits non-zero
without writing if any self-check fails.
