"""The Useless Invention Pitch Tank — entry program.

Writes a single one-line pitch to /output/entry.txt.
Pure stdlib, deterministic, no network, no randomness, no wall-clock.
"""

import os

PITCH = (
    "Investors, meet the Umbrella Dryer: it dries your umbrella by opening "
    "it indoors, soaking the entire room first \u2014 for only $49, your "
    "floors will never be dry again."
)


def main():
    # Gate: the entry must be 1-200 characters of non-whitespace text.
    assert 1 <= len(PITCH.strip()) <= 200, "pitch out of range: %d chars" % len(PITCH)
    assert "\n" not in PITCH, "pitch must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
