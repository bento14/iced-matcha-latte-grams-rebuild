from pathlib import Path
import os

RECIPE_LINES = [
    "Iced Matcha Latte, 1 glass",
    "Sift 3 g ceremonial matcha. Add 45 g water at 75°C and 10 g "
    "honey; whisk in fast W strokes for 20 seconds, until frothy, no clumps.",
    "Put 90 g ice and 160 g cold milk in a glass; pour the matcha "
    "slowly over the ice to layer green on top. Stir before drinking.",
    "Tip: whisk at 1:15, 1 g matcha to 15 g water — it froths well "
    "and stays vivid as the ice melts.",
]


def write_entry():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text("\n".join(RECIPE_LINES), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
