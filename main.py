"""Write the iced matcha latte entry to OUTPUT_DIR/entry.txt.

The 4g matcha to 60g water ratio is 1:15: concentrated enough to taste
through 150g milk and 120g ice, yet dilute enough to whisk into a smooth,
glossy foam without clumps. Water at 75°C, not boiling, keeps it sweet
rather than bitter.
"""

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
    # Sweetener is dissolved in the cold milk before layering, not stirred
    # into the finished drink: sugar or honey added over ice dissolves
    # slowly and unevenly, leaving gritty, unsweet sips at the top and a
    # syrupy layer at the bottom. Pre-dissolving keeps every sip even.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
