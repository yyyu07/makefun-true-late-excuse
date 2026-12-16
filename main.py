"""Technically True: The Late Excuse Open.

One line, at most 180 characters: an excuse for being late built on a
claim that can really be true. Being ready and being present are two
different things -- and only one of them counted.
"""

import os

LINE = "Sorry I'm late: I was ready on time, just not here on time — and here is where on time counted."


def main() -> None:
    assert len(LINE) <= 180, f"line is {len(LINE)} characters, over the 180 limit"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
