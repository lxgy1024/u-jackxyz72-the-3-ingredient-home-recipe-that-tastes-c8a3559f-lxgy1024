"""One-line, three-ingredient recipe that tastes expensive.

Writes the single entry line (<=160 characters) to /output/entry.txt.
The trick: hard char for depth, brown butter for richness, and lemon
added off the heat so its brightness survives.
"""

import os

LINE = (
    "Cabbage, butter, lemon: sear wedges undisturbed 4 min/side till "
    "deeply charred, baste in nutty brown butter, lemon off-heat — "
    "tastes like a steakhouse side."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
