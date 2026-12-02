"""Standup Alibi Sprint — entrypoint.

Writes the alibi (one line) to the entry output file.
"""
import os

# The alibi: one line, delivered with a straight face.
LINE = (
    "Sorry I missed standup — my cat sat on my laptop, and per company policy, "
    "whoever is sitting is the one who gives the update."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
