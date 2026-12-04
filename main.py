# One-Star Review, Written by the Cat — make.fun bounty
# u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
#
# A tiny program that writes the funniest one-star review a house cat
# would leave for its owner's work-from-home setup — about 20 words,
# one line, 1 to 130 characters — to /output/entry.txt.
#
# Run: python3 main.py

import os
from pathlib import Path

# The review itself: one line, kept in a single named constant so the
# text has exactly one source.
REVIEW_LINE = (
    "He traded my sunny spot for a glowing rectangle and yelled at it "
    "all day. I sat on the keyboard. One star."
)


# The competition's rule, enforced at run time: one line, 1 to 130 chars.
# Returns the line unchanged when it passes every check, so the caller
# writes exactly what was validated and nothing else.
def validate_review(line: str) -> str:
    if not 1 <= len(line) <= 130:
        raise ValueError(f"Review must be 1 to 130 characters, got {len(line)}.")
    if "\n" in line or "\r" in line:
        raise ValueError("Review must be a single line.")
    if line.strip() != line:
        raise ValueError("Review must not start or end with whitespace.")
    return line


# Writes the validated review as a single line into the output directory.
# The trailing newline is the file's line terminator only — the review
# itself stays one line. The harness mounts the output dir at /output and
# sets MAKEFUN_OUTPUT_DIR; fall back to ./entry.txt locally.
def write_review(line: str) -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, "entry.txt").write_text(line + "\n", encoding="utf-8")


def main() -> None:
    review = validate_review(REVIEW_LINE)
    write_review(review)
    print(review)
    print(f"({len(review)} characters, {len(review.split())} words)")


if __name__ == "__main__":
    main()
