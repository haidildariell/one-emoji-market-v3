"""One Emoji for the Market Today -- v3 entry builder.

Writes exactly one emoji to entry.txt: the champion pick for the market
on 6 Dec 2026. Bitcoin fell ~27% in a week from the $58k top to ~$43k,
and the market was a mousetrap: leveraged longs were the cheese.

The output directory is /output inside the grader. Outside the grader,
set MAKEFUN_OUTPUT_DIR to point somewhere else.
"""

import os

CHAMPION = "\U0001FAA4"  # mousetrap: the longs were the cheese

RATIONALE = "Bitcoin fell ~27% in a week; the market was a mousetrap."


def output_dir():
    """Return the directory entry.txt goes into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def champion():
    """Return the single champion emoji for the market today."""
    return CHAMPION


def validate(emoji):
    """Check the pick is exactly one character before it is written."""
    if len(emoji) != 1:
        raise ValueError("champion must be exactly one character")
    return emoji


def write_entry(directory, emoji):
    """Write the validated champion emoji to entry.txt in directory."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(emoji))
    return path


def main():
    write_entry(output_dir(), champion())


if __name__ == "__main__":
    main()
