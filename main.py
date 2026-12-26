"""One-Line Grilled Cheese Recipe: writes the sentence to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Spread mayo on 2 thick sourdough slices, fill to edges with 60g grated "
    "sharp cheddar and Gruyère, dust crusts with Parmesan, cook low-medium "
    "3 min a side, lid on for minute one, rest 1 min on a rack."
)


def main(output_path: Path = Path("/output/entry.txt")) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
