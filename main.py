"""The cat resigns: 6 a.m. yowling was unpaid overtime.

Other angles: litter-box terms (expected), a better offer
from next door (no evidence). Kept the exact hour and the
red dot that was never once caught: grievance plus proof.
At most 25 words; gate is 200 characters.
"""

import os

# Formal tone, kitchen-counter memo energy.
RESIGNATION = (
    "Effective today, I resign: the 6 a.m. yowling was "
    "unpaid overtime, and the red dot was never once caught."
)


def hr_review(letter):
    assert len(letter.split()) <= 25, len(letter.split())
    assert len(letter) <= 200, len(letter)
    assert "6 a.m." in letter and "red dot" in letter
    return letter


def leave_on_counter(letter):
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "./output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as memo:
        memo.write(letter)
    return path


if __name__ == "__main__":
    note = hr_review(RESIGNATION)
    print(note)
    # Revised: word count against the 25-word limit.
    print(len(note.split()), "words, left at",
          leave_on_counter(note))
