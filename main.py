"""A Dog's One-Line Yelp Review - a make.fun entry by @liu-ruofan.

The program writes a single one-line Yelp review written by a dog
(at most 200 characters) to /output/entry.txt, where the competition's
gate and judge read it.

The review is assembled from its two beats - the dog's verdict on the
vacuum, and the star-rating joke that lands it - so each half can be
sharpened on its own in later rounds.
"""

import os
import sys

VERDICT = (
    "★★★★☆ The vacuum roared, I barked it into the closet, "
    "it has not moved since — "
)
PUNCHLINE = (
    "five stars for the hiding spot, minus one because it still "
    "smells like thunder and my stolen socks."
)
LINE = VERDICT + PUNCHLINE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def build_line() -> str:
    """Return the review line, checked against the gate's limits."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
