"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line (at most 199 characters) to /output/entry.txt,
exactly as the sealed scorer for this make.fun bounty reads it.
"""

import os

LINE = (
    "Restart required in 10 minutes. We chose the exact moment "
    "your unsaved work finally made sense. Save everything. "
    "We will not."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, never only white space.
    # The punchline lands last: we save nothing, on purpose.
    assert LINE.strip() and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
