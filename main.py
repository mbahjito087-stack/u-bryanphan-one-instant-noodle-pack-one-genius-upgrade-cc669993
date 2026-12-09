"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence to /output/entry.txt: the one
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl. The sentence is fixed in this file, so every run produces the
exact same output.
"""

import os

ENTRY = (
    "Drop in a jammy soft-boiled egg, its molten golden yolk spilling "
    "into the steaming broth to turn plain noodles into a silky, "
    "restaurant-worthy bowl."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-180 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read the file back and confirm it holds exactly the sentence we
    # intended: no trailing newline, no stray whitespace, valid UTF-8.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written entry does not match the sentence")


if __name__ == "__main__":
    main()
