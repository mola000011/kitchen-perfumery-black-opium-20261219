#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Mass accounting, stated in the text itself: 30 g mixed in, about 25 g bottled.
The 2.0 g of coffee grounds leave with the strainer and hold about 3 g of
alcohol, so the tincture is about 21 g and the finished bottle about 25 g.

Writes one beginner DIY perfume recipe (kopi tubruk angle) to
/output/entry.txt. Standard library only.
"""
import os

TEXT = (
    "KOPI TUBRUK BLACK OPIUM - an inspired-by DIY perfume. Mix 30 g, bottle about 25 g: "
    "the spent grounds are strained out, taking about 3 g of alcohol with them.\n"
    "Scent 6.0 g (20% of the starting mix): black coffee 2.0 g, vanilla 0.8 g, jasmine 0.5 g, "
    "orange blossom 0.5 g, pear 0.5 g, pink pepper 0.3 g, patchouli 0.6 g, cedarwood 0.8 g - "
    "oils, except the coffee. Carrier: 24 g perfumer's alcohol (or 190-proof vodka).\n"
    "1. Steep the finely ground kopi tubruk in the alcohol for 48 hours, then strain through a "
    "coffee filter - the liquid that comes through is your coffee tincture, about 21 g.\n"
    "2. Stir in the vanilla, jasmine, orange blossom and pear oils, then the pink pepper, "
    "patchouli and cedarwood oils. Shake 30 seconds.\n"
    "3. Macerate 4 weeks in a cool, dark cupboard, shaking weekly; rest 1 more week after the "
    "first spray test.\n"
    "Patch test: dab once on the inner forearm and wait 24 hours; stop if it reddens or itches. "
    "Keep off eyes and broken skin; label the bottle.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
