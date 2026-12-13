"""Coco Mademoiselle inspired-by DIY perfume recipe.

Writes one short, original homemade perfume recipe to /output/entry.txt.
Python 3.13 standard library only, deterministic, no network access.
"""

import os

# Recipe title and what you need.
TITLE = "Sunlit Rose - a Coco Mademoiselle inspired blend you can mix at home"

NEED = (
    "You need: a small clean spray bottle, 30 ml perfumer's alcohol "
    "(plain vodka works), a teaspoon and a funnel."
)

# The blend, built in the order the notes appear on skin:
# bright citrus top, soft floral heart, warm powdery base.
TOP = (
    "1. Pour the alcohol into the bottle. Add 4 drops bergamot and "
    "3 drops Sicilian orange oil - the bright, sparkling top."
)

HEART = (
    "2. Add 3 drops May rose, 2 drops jasmine and 2 drops lychee "
    "fragrance oil - the soft, fruity floral heart."
)

BASE = (
    "3. Add 2 drops patchouli, 1 drop vetiver, 2 drops vanilla and "
    "2 drops white musk - the warm, powdery base that makes it last."
)

FINISH = (
    "4. Cap the bottle, shake gently for ten seconds and rest it "
    "overnight so the notes settle together."
)

WEAR = (
    "5. Spray on your wrists and neck: citrus first, then rose and "
    "lychee, drying down to soft vanilla musk. Keep out of sunlight."
)

RECIPE = "\n".join([TITLE, "", NEED, "", TOP, HEART, BASE, FINISH, WEAR]) + "\n"


def check_recipe(text):
    """The gate needs 1 to 800 UTF-8 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > 800:
        raise ValueError("recipe is %d characters, over the 800 limit" % len(text))
    text.encode("utf-8")
    return text


def main():
    text = check_recipe(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
