import os
from pathlib import Path

ENTRY = (
    "Perfect Iced Matcha Latte: Sift 4g ceremonial matcha into a bowl. "
    "Add 60g water at 75°C and whisk in a zigzag M for 20-30 seconds until glossy foam forms, lump-free. "
    "Stir 10g sugar or honey into 150g cold milk until dissolved, so sweetness is even. "
    "Fill a glass with 120g ice, add milk, then slowly pour matcha over a spoon onto the ice so it layers on top. "
    "Stir before drinking. "
    "Tip: matcha to water at 1:15 and 75°C stays smooth; boiling water makes it bitter."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
