"""Write one original one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my alarm and I are in couples therapy, "
    "and it chose today to set a boundary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
