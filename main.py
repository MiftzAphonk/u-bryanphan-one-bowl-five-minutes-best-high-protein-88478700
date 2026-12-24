"""Dessert in a bowl — entry for make.fun u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.

Flavor first: salty-sweet peanut butter and honey folded into thick Greek
yogurt, banana and crushed peanuts for bite, cinnamon on top. Everyday
ingredients, 30 seconds of stirring, roughly 35g of protein.
Gate: one line of 1 to 180 characters written to /output/entry.txt.
"""

import os

LINE = "Greek yogurt + peanut butter + honey, banana coins, crushed peanuts, cinnamon: stir 30 seconds — thick, salty-sweet, ~35g protein, tastes like dessert in a bowl."


def write_entry() -> str:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return LINE


if __name__ == "__main__":
    print(write_entry())
