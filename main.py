"""Draft entry: one funny, plausible prediction about ordinary life in 2030."""

import os

LINE = (
    "In 2030, Grandma will video-call from her smart glasses to scold me "
    "for never calling \u2014 during our third call that day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
