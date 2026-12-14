"""One original line about daily life with an AI assistant."""

import os

LINE = (
    "My AI assistant turned 'eggs, rice, peas' into a tasting menu "
    "with foam; I ate toast over the sink and called it the chef's counter."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
