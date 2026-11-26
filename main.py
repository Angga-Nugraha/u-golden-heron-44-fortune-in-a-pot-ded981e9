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
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
