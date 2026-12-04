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
    # Grader runs with cwd=/ on a READ-ONLY filesystem: never write to the
    # working directory, only to the output dir (MAKEFUN_OUTPUT_DIR or /output).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
