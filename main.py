"""Entry for the AI Coworker One-Liner Sprint on make.fun.

Writes one funny line about working with an AI coworker to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "I promoted my AI coworker to senior: it still makes the same "
    "mistakes, but now with citations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
