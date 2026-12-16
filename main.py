"""The funniest one-line text your cat would send at 3 a.m.

Entry gate: UTF-8 text of 1 to 120 characters in
/output/entry.txt. The judge's order is funniest, most human, most original cat text, one line of at most 120 characters, not a generic meme, so the drafts
below were marked in that same order before the winner was chosen.
"""

import os
from collections import namedtuple

Draft = namedtuple("Draft", "text scores")
ALTERNATIVES = [
    Draft('you are asleep on my side of the bed again. move over or i sit on your face. choose wisely.', (4, 4, 3)),
    Draft('3:04am. bowl half empty. i have alerted the hallway. your move.', (4, 4, 4)),
    Draft('the red dot is back and you are sleeping through our finest hour.', (3, 3, 4)),
]

CHOSEN = 'wake up. bowl is at 40%, i can see the bottom, and i have filed this complaint with the hallway.'


def main():
    assert 1 <= len(CHOSEN) <= 120
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CHOSEN + "\n")
    print(CHOSEN)


if __name__ == "__main__":
    main()
