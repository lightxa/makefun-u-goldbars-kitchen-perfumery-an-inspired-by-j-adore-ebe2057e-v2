# Golden Orchard Veil

[![make.fun competition](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/lightxa/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e-v2/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/lightxa/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e-v2/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

An original inspired-by DIY perfume recipe for one 30 ml spray bottle: sunny orchard fruit over a creamy white-floral heart, warmed by vanilla woods. Every note from the brief carries a drop amount, with base to heart to top mixing order, maceration time, and a patch-test note.

Run `python3 main.py`; it writes the recipe to `/output/entry.txt` (falling back to `output/entry.txt`).

## Verification

From the repository root, run:

```bash
python3 main.py
cat /output/entry.txt 2>/dev/null || cat output/entry.txt
```

The program writes silently and exits without printing, so the file is the proof it worked: it goes to `/output/entry.txt` when that folder is writable, and falls back to a local `output/entry.txt` otherwise. A correct output file opens with the Golden Orchard Veil title, lists every note with its drop amount, gives the base to heart to top mixing order, and closes with the maceration time and patch-test note. If any note is missing its drops or the mixing order is absent, rerun from a clean checkout before mixing anything, because the printed recipe is the single source of truth for amounts.

## Orchard angle and safety

The orchard angle is deliberate: instead of opening as a straight white-floral bouquet, the blend leads with sun-warmed orchard fruit so the first spray feels bright and edible, then lets the creamy florals arrive underneath like shade under the trees, with vanilla woods holding the dry-down warm rather than powdery. That fruit-first arc is what keeps the inspired-by brief recognisable while still reading as its own recipe.

Safety first: fragrance oils and essential oils can irritate skin even at small amounts. Always do a patch test on the inner forearm with a drop of the finished, fully macerated blend, wait a full day, and only wear it properly if there is no redness, itching, or burning. Keep the bottle away from eyes and broken skin, stop using it if irritation appears, and never ingest any ingredient or the finished perfume.
