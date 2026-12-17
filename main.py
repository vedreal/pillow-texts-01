"""Write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "You drooled on me, flipped me for the cool side, "
    "then hugged the blanket instead. I know where I stand."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only whitespace, ends with a period.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
