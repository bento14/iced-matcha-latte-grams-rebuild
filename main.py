import os

ENTRY = """Iced Matcha Latte (1 glass)
Sift 4 g ceremonial matcha into a bowl. Add 50 g water at 80°C; whisk in a fast M motion for 20 seconds until smooth, lightly frothy and clump-free.
Put 100 g ice, 180 g cold milk and 12 g honey in a glass; stir. Slowly pour the matcha over the ice so it layers on top. Stir before drinking.
Tip: never use boiling water—it turns ceremonial matcha bitter; 80°C keeps it sweet and vivid green."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
