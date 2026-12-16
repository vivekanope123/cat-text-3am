"""The funniest one-line text your cat would send at 3 a.m.

Gate: /output/entry.txt, UTF-8, one line of at most 120 characters,
not a generic meme. Judge order: funniest, most human, most
original cat text. Drafts were scored in that order; the winner is
verified against them before anything is written.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CatText:
    text: str
    funny: int
    human: int
    original: int

    @property
    def total(self):
        return self.funny + self.human + self.original


RUNNERS_UP = [
    CatText("you are asleep on my side of the bed again. move over "
            "or i sit on your face. choose wisely.", 4, 4, 3),
    CatText("3:04am. bowl half empty. i have alerted the hallway. "
            "your move.", 4, 4, 4),
    CatText("the red dot is back and you are sleeping through our "
            "finest hour.", 3, 3, 4),
]

# Lowercase, precise about the bowl percentage, and escalating
# through official channels: the complaint filed with the hallway is
# the bureaucratic flourish that makes it sound like this cat.
WINNER = CatText(
    "wake up. bowl is at 40%, i can see the bottom, and i have filed "
    "this complaint with the hallway.", 5, 5, 5)

LIMIT = 120


def verify():
    # Clear margin over rival cat texts, exact 120 cap, lowercase
    # voice preserved, and the hallway complaint must remain.
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert WINNER.text == WINNER.text.lower()
    assert "hallway" in WINNER.text
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
