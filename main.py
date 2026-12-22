import os

ENTRY = """Golden Orchard Veil (30 ml spray)
Original inspired-by blend, not J'adore's formula: orchard fruit over creamy white florals and vanilla woods, bright first, musky by evening. Use skin-safe fragrance oils; bergamot FCF.
Base (drops): musk 6, vanilla 4, cedar 3, blackberry 3.
Heart (drops): jasmine 7, lily-of-the-valley 5, tuberose 4, freesia 4, rose 5, orchid 3, plum 3, violet 3.
Top (drops): pear 5, melon 4, magnolia 3, peach 4, mandarin 5, bergamot 4.
Mix: Put 20 g perfumer's alcohol in the clean bottle, add the base oils, and swirl until clear. Add the heart oils next, swirling often so the florals bloom evenly. Finish with the top oils, cap, and shake gently for 20 seconds.
Macerate 14 days in the dark, shaking daily; rest 2 more days before wearing.
Patch test inside one elbow for 24 hours; skip it if red or itchy, keep off broken skin, and obey each supplier's skin limit.
"""


def main():
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
