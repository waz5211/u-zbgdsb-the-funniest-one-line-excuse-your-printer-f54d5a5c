"""Write the printer's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You fed me damp A4, ignored my cyan warning since March, then wanted "
    "page 2 of your visa form at 8:57, so I ate it and blinked orange."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
