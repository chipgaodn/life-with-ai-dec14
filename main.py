"""One Line, Real Laughs: Life With AI Assistants entry.

Writes a single funny line about daily life with an AI assistant to
/output/entry.txt. Deterministic: same line on every run.
"""

import os

LINE = (
    "My AI assistant runs my calendar, orders food, and remembers "
    "Mum's birthday — I'm just the hands it rents to open jars."
)


def main():
    # Gate: /output/entry.txt must be 1-140 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
