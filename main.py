"""The Funniest Excuse for Skipping a Meeting.

Writes one line (at most 140 characters): a deadpan excuse for
skipping a meeting, the kind a person would actually send to their
team. Deterministic, standard library only, no network.
"""

import os

EXCUSE = (
    "Sorry, can't make it \u2014 my cat walked across the keyboard, "
    "joined the meeting herself, and honestly she had better points "
    "than me."
)

MAX_LENGTH = 140


def validate(line: str) -> str:
    """Return the line if it is a valid entry, else raise."""
    if not line or line.isspace():
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError("excuse must be at most 140 characters")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
