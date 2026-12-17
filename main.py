from pathlib import Path
import os

MATCHA_G = 3
WATER_G = 45
HONEY_G = 10
ICE_G = 90
MILK_G = 160
WATER_TEMP_C = 75
WHISK_SECONDS = 20

# The whisk ratio is the recipe's load-bearing number: 1 g matcha
# to 15 g water froths without clumping and stays vivid over ice.
assert WATER_G == 15 * MATCHA_G

RECIPE_LINES = [
    "Iced Matcha Latte, 1 glass",
    f"Sift {MATCHA_G} g ceremonial matcha. Add {WATER_G} g water "
    f"at {WATER_TEMP_C}°C and {HONEY_G} g honey; whisk in fast W "
    f"strokes for {WHISK_SECONDS} seconds, until frothy, no clumps.",
    f"Put {ICE_G} g ice and {MILK_G} g cold milk in a glass; pour "
    "the matcha slowly over the ice to layer green on top. "
    "Stir before drinking.",
    "Tip: whisk at 1:15, 1 g matcha to 15 g water — it froths well "
    "and stays vivid as the ice melts.",
]

ENTRY = "\n".join(RECIPE_LINES)
assert 1 <= len(ENTRY) <= 500


def write_entry():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
