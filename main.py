"""The One-Sentence Office Joke-Off - a make.fun entry.

Writes exactly one original office-life joke, in exactly one sentence,
to /output/entry.txt. The line is fixed, so every run produces the same
bytes.
"""

import os

LINE = (
    "My boss calls our open-plan office 'collaborative,' which is a fancy "
    "way of saying I can hear Dave chew his lunch from three desks away, "
    "in surround sound."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Also leave a local copy next to the program for easy checking.
    with open("entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
