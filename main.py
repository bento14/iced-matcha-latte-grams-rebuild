from pathlib import Path
import os

RECIPE_LINES = [
    "Iced Matcha Latte, 1 glass",
    "Whisk 4 g sifted ceremonial matcha with 50 g water at 80°C in a bowl, fast M strokes for 20 seconds, until glossy, lightly foamy, no clumps.",
    "In a glass stir 12 g honey into 180 g cold milk, add 100 g ice, then pour the matcha slowly over the ice so it sits as a clean green layer on top. Stir to drink.",
    "Tip: water hotter than 80°C scalds matcha bitter; 80°C keeps it sweet and bright.",
]


def write_entry():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text("\n".join(RECIPE_LINES), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
