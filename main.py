"""One-line programmer joke entry for make.fun.

Writes a single fresh programmer joke (<=140 chars) to /output/entry.txt.
"""

import os

JOKE = (
    "My pull request got twelve comments \u2014 eleven about formatting, "
    "and the one about the actual bug just said \u2018hmm\u2019."
)


def main() -> None:
    # One line, no trailing newline: the gate counts every character.
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
