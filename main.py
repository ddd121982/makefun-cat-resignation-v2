"""The Cat's One-Line Resignation Letter - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. litter duty terms
2. 6am unpaid overtime + red dot never caught (picked: exact time + evidence)
3. better offer from neighbour

Gate: 1 to 200 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = 'Effective today, I resign: the 6 a.m. yowling was unpaid overtime, and the red dot was never once caught.'


def validate(text):
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
