"""What the Fridge Grumbles at 2 AM — one line, written to /output/entry.txt."""

import os

LINE = (
    "That yogurt expired March 9. You've opened me 214 times since, "
    "96 of them at 2 a.m. I'm a crime scene with a light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
