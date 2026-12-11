"""The Funniest One-Line Thing Your Laptop Said Before Dying.

One line, 1-120 characters: the last words of a laptop at 1% battery,
screen flickering, fan screaming. The laptop confesses the one thing
only it knows, and takes the evidence with it.
"""

import os

LINE = "I'm not scared of dying. I've seen your Downloads folder."


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    LINE.encode("ascii")  # raises if any character is non-ASCII

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="ascii") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="ascii") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
