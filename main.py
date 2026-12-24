"""Write one line from a suitcase's point of view to /output/entry.txt."""

import os

LINE = (
    "You packed me for a week of adventure, sat on me to force the "
    "zipper shut, dragged me over every curb in the city, and still "
    "blame me when the souvenirs don't fit on the way home."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
