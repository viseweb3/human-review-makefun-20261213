"""One-line review of being human, written for a make.fun bounty."""

import os

ENTRY = (
    "Five stars for sunsets, minus three because your knees announce "
    "weather, your brain replays awkward hellos from 2014, and lunch "
    "requires dishes. ★★☆☆☆"
)


def main() -> None:
    # Bounty limits: one sentence, at most 180 characters and 25 words,
    # closing on the star rating that the joke itself has just earned.
    assert len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
