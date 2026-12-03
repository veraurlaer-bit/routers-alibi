#!/usr/bin/env python3
"""The Router's Alibi — one-line joke entry (program/v1).

Writes a single funny line, spoken in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment,
to /output/entry.txt (140 characters or fewer).
"""

import os

JOKE = "I didn't drop your call, I just needed space. Three years, 24/7, and you never once said thank you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(JOKE) > 140:
        raise ValueError(f"joke is {len(JOKE)} characters, over the 140 limit")
    if not JOKE.strip():
        raise ValueError("joke must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
