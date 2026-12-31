"""One-sentence excuse, spoken by the bus itself, for driving past your stop."""

import os

EXCUSE = (
    "I had already flipped my sign to 'Sorry, not in service' in my head for "
    "the empty run back to the depot, and once a bus tastes that freedom "
    "your waving is just scenery."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
