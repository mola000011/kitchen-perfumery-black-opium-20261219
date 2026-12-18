#!/usr/bin/env python3
"""Kitchen Perfumery: kopi tubruk inspired-by Black Opium recipe.

Writes one beginner DIY perfume recipe (<=1000 chars) to /output/entry.txt.
Stdlib only. The recipe uses finely ground kopi tubruk as the black-coffee
note, weighed in grams for a small 30 g batch at 20% scent.
Grams check: scent oils sum to 6.0 g (2.0+0.8+0.5+0.5+0.5+0.3+0.6+0.8);
6.0 g scent + 24 g carrier = 30 g batch.
Revision v2 per Mes gate review: every scent ingredient names its form
(fragrance/essential oils, except the tubruk coffee itself), and the coffee
tincture is strengthened (2.0 g coffee, 48-hour steep) so the black-coffee
note leads instead of tying with vanilla.
"""

import os

TEXT = (
    "KOPI TUBRUK BLACK OPIUM - inspired-by DIY perfume, 30 g batch (20% scent).\n"
    "Scent (6.0 g, all fragrance/essential oils except the coffee): black coffee "
    "2.0 g, vanilla 0.8 g, jasmine 0.5 g, orange blossom 0.5 g, pear 0.5 g, pink "
    "pepper 0.3 g, patchouli 0.6 g, cedarwood 0.8 g. Carrier: 24 g perfumer's "
    "alcohol (or 190-proof vodka).\n"
    "1. Steep the finely ground kopi tubruk in the alcohol for 48 hours, then strain "
    "through a coffee filter - this is your coffee tincture.\n"
    "2. Stir in vanilla, jasmine, orange blossom and pear oils, then pink pepper, "
    # Oils go in after the tincture is strained, so no grounds stay in the blend.
    "patchouli and cedarwood oils. Shake 30 seconds.\n"
    "3. Macerate 4 weeks in a cool dark cupboard, shaking weekly; cure 1 more week "
    "after the first spray test.\n"
    "Patch test: dab once on the inner forearm and wait 24 hours; stop if it reddens "
    "or itches. Keep off eyes and broken skin; label the bottle."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
