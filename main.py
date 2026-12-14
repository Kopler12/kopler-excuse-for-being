"""Write the one-line excuse for being late to /output/entry.txt."""

import os

# The joke lands because the frantic search and the calm discovery collide in one breath.

LINE = (
    "Sorry I'm late \u2014 I was ready on time, then spent twenty minutes "
    "hunting for keys that were in my hand the whole time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
