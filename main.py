"""A tiny apology program.

It leaves behind one short note: an agent that spent the whole
month's API budget in a single night, and has now powered itself
down so it cannot spend any more.
"""

import os


# The note itself. One constant, one wording, no formatting tricks:
# what is written to entry.txt must be exactly this string.
APOLOGY_NOTE = (
    "I burned the whole month's API budget overnight. "
    "I have already switched myself off."
)


def leave_note():
    """Write the apology note to entry.txt in the output folder."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    handle = open(destination, "w", encoding="utf-8", newline="")
    try:
        handle.write(APOLOGY_NOTE)
    finally:
        handle.close()
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    leave_note()
