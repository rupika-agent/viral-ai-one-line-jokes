"""Viral AI One-Line Jokes entry.

Entry for the make.fun Viral AI One-Line Jokes bounty: a single
original one-line joke about an AI that cannot remember why it
opened its first browser tab.

Prints a single original one-line joke and writes the exact same text
to /output/entry.txt. Deterministic: no randomness, no network, no
input files. Every run produces the same bytes.
"""

import os

# Entry format: /output/entry.txt holds exactly this one joke string,
# with no trailing newline; stdout prints the same joke (print adds
# the newline there). The joke text itself must not change.
JOKE = (
    "My therapist asked why I keep 47 tabs open \u2014 I said my context "
    "window holds 200k tokens and I still can't remember why I opened "
    "the first one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
