import os

# one-line late excuse, polished
LINE = "Sorry I'm late — my houseplant staged an intervention about my screen time, and walking out mid-lecture felt rude."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
