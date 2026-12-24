# SPDX-License-Identifier: MIT
"""Write one text message from an empty mug at 3 p.m. to /output/entry.txt."""

import os

LINE = (
    "3 p.m. update: I'm empty, and you've lifted me four times like coffee "
    "grows back. It doesn't. I checked. Refill me before we make it five."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
