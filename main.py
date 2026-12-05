#!/usr/bin/env python3
"""Indonesia in One Line.

Writes a single vivid line promoting Indonesia to /output/entry.txt,
deterministically, using only the standard library.
"""

import os

LINE = (
    "At dawn in Bali, mist lifts off the rice terraces of Tegalalang "
    "while a farmer in a conical hat wades barefoot through the paddies "
    "-- Indonesia is not a postcard, it is a morning you can walk into."
)


def main():
    # The gate allows 1 to 280 characters; keep the line inside it.
    assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
