"""One line: the worst advice I ever actually followed.

Writes the entry text to /output/entry.txt for the program/v1 harness.
The gate is 1-140 characters of UTF-8 on a single line.
"""

import os

# First draft ran 143 characters, over the gate; this cut keeps the advice,
# the 4K evidence, and lands the cost in the final word.
LINE = (
    "'Dance like nobody's watching,' they said; HR was watching in 4K "
    "and opened my performance review with the replay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
