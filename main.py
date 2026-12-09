#!/usr/bin/env python3
"""Write one line: the funniest thing the owner's phone would say.

The phone has been unlocked 214 times today and still does not know the
owner's mother's birthday — but sure, the phone is the one with the
memory problem. The phone's voice (unlock counts, memory) plus a real
observation, with the accusation turned back on the owner.
"""
import os

ENTRY = "You've unlocked me 214 times today and I still don't know your mother's birthday — but sure, I'm the one with the memory problem."

# The entry is one line, exactly 129 characters, with no trailing newline.
# The phone's voice is right (unlock count, memory) and the observation is
# real; the punchline turns the accusation back on the owner. The number
# 214 is specific, not "a lot".
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
