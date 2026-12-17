"""Write one funny line spoken by a pillow defending itself."""

from pathlib import Path

LINE = (
    "My alibi? Six years of his drool. I wasn't keeping him late; "
    "I was holding his head hostage until I got one dry hour."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
