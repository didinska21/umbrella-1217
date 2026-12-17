"""Vanishing umbrella excuse entry writer.

The umbrella's defence in its own voice: left in a taxi in March,
borrowed back in June, opened indoors like a curse, it accepted the
driver's offer of a better life. Kept as one immutable constant and
written verbatim as a single line, well inside the 280-character cap
so the betrayal reads in one breath.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "You left me in a taxi in March, borrowed me back in June, then "
    "opened me indoors like a curse. I didn't vanish in the rain; I "
    "finally accepted the driver's offer of a better life."
)


def main():
    """Write ENTRY verbatim to OUTPUT_PATH, creating the directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
