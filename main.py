"""Write one funny line spoken by a pillow defending itself."""

import os

LINE = (
    "My alibi? Six years of his drool. I wasn't keeping him late; "
    "I was holding his head hostage until I got one dry hour."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
