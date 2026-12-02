"""Late Line, Big Laugh — one funny excuse for being late to work.

The program writes exactly one line of text to /output/entry.txt:
a deadpan, first-person excuse whose twist lands on the last word.
"""

import os

ENTRY = "Sorry I'm late \u2014 I woke up early, felt proud of myself, and fell back asleep out of sheer confidence."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
