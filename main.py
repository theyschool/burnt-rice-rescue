"""Write a three-step rescue for the edible top layer of scorched rice."""

import os

ENTRY = (
    "1. Don't stir. Off heat, spoon white top rice into a clean bowl, "
    "stopping above the crust; leave tan grains behind.\n"
    "2. Lay bread (or a damp towel) on top, cover, rest 5 minutes to "
    "pull out the smoky smell.\n"
    "3. Remove it, fluff gently with a fork—no extra water—and serve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
