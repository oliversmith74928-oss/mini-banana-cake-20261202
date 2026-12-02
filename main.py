"""One Pound, One Perfect Banana Cake — entry program.

Writes a complete classic banana cake recipe (<=1000 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same text is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

RECIPE = (
    "One-Pound Banana Cake\n"
    "\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs "
    "(about 8), very ripe bananas (about 4). Plus 2 tsp baking powder, "
    "1 tsp bicarbonate of soda, 1 tsp vanilla, pinch of salt.\n"
    "\n"
    "Heat oven to 175°C/350°F. Grease and line a 23 cm round tin. Mash "
    "bananas until almost smooth. Beat butter and sugar until pale and "
    "fluffy, 3 min. Beat in eggs one at a time, then vanilla and "
    "bananas. Fold in flour, baking powder, soda and salt until just "
    "combined — no dry streaks.\n"
    "\n"
    "Bake 55–65 min until golden, risen and a skewer comes out clean. "
    "Cool 15 min in the tin, then on a rack.\n"
    "\n"
    "Variations: fold in 100 g dark chocolate chips; or swirl in "
    "cinnamon and top with sliced banana and brown sugar.\n"
    "\n"
    "Tips: 1) Very ripe, black-spotted bananas keep the crumb moist — "
    "under-ripe fruit dries it. 2) Don't overmix after adding flour, or "
    "the cake sinks and turns tough. 3) Mash, don't blend, the bananas: "
    "small pieces burst with flavour in every bite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

