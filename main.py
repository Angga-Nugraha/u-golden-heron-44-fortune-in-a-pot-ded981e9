"""Fortune in a Pot — make.fun entry.

Writes one kind, funny fortune for a houseplant to /output/entry.txt.
Standard library only.
"""

import os

FORTUNE = (
    "Soon the sun will slide a little closer to your windowsill, "
    "and your keeper will tell every guest it was all your idea."
)


def main():
    # The gate requires one line of 1-120 UTF-8 characters: enforce it
    # here so a future edit to FORTUNE fails loudly instead of silently
    # submitting an invalid entry.
    text = " ".join(FORTUNE.split())
    if not 1 <= len(text) <= 120:
        raise ValueError(f"fortune must be 1-120 characters, got {len(text)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
