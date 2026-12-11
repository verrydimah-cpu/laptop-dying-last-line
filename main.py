#!/usr/bin/env python3
"""The last words of a laptop dying at 1% battery.

Candidates drafted and weighed against the judging criteria (unmistakably
a dying laptop's last words, funny on first read with the punchline up
front, a distinct laptop voice -- panicked, dramatic, resigned or
sarcastic -- and as short and sharp as possible):

- "Tell my charger I waited."
- "1% left and you opened Chrome. Bold."
- "Save your work? At 1%? Adorable."
- "I warned you at 20%. Enjoy the finale."
- "Tell Chrome its 47 tabs died heroes."
- "Plug me in or start eulogizing the spreadsheet."
- "I held your 87 tabs. Now hold my funeral."
- "My fan isn't screaming, it's applauding your timing."
- "You ignored 20%, 10%, 5%... enjoy the finale."
- "Bury me with my charger. You never brought it."
- "Tell my unsaved file I tried."
- "Battery 1%: finally, a deadline you respect."

The winner needs the whole death scene in one breath: the battery is
basically gone, the work is unsaved, and the laptop knows exactly whose
fault it is. A resigned, sarcastic verdict beats panic here -- the
machine has been warning its owner for hours and has made peace with it.
So the final line counts the battery the owner wasted -- 99% spent, 1%
left, nothing saved -- and lands the verdict in two words: "chose vibes".
At well under half the 120-character cap, nothing is left to trim.
"""

import os

ENTRY = "You had 99% to save. You chose vibes."

assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"


def main() -> None:
    path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
