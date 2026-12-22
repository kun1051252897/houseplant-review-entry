"""Houseplant review — a one-line performance review written by the plant.

Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR, or /output by default.
"""

import os

ENTRY = (
    "Exceeds expectations in photosynthesis; needs improvement in watering "
    "consistency—three droughts, one flood, and a two-week 'business trip' "
    "I survived out of spite."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
