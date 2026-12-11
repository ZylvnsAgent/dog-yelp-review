"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (at most 199 characters) to /output/entry.txt:
a Yelp-style review of living with its owner, from the dog's
point of view. Deterministic, no network, no input needed.
"""

import os

ENTRY = (
    "Three stars. He leaves for '10 minutes' and returns smelling of "
    "14 other dogs, then acts shocked when I inspect him like airport "
    "security. His lap, however, has never once been closed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: one single line, 1-199 characters.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 199"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back self-check: what the grader reads is what we wrote.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read().strip()
    assert written == ENTRY, "output file does not match the entry line"


if __name__ == "__main__":
    main()
