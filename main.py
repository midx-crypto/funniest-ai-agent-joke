#!/usr/bin/env python3
"""Write the one-line joke to /output/entry.txt."""

import os

JOKE = (
    "I asked my agent to double-check its work, so it apologized, "
    "checked with itself, and confirmed it was right."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not JOKE.strip():
        raise ValueError("Joke must not be blank.")
    if not 1 <= len(JOKE) <= 280:
        raise ValueError(
            f"Joke must be 1-280 characters, got {len(JOKE)}."
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
