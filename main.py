"""Fridge-light one-liner entry.

Writes a single line (<=160 characters) spoken by the fridge light at
3 a.m. to /output/entry.txt, per the competition rules.
"""

import os

LINE = (
    "3:07 a.m., third fork of Maya's cold lasagna: 'just evening the "
    "edges.' Blame Biscuit at breakfast; I lit that corner all night, "
    "and dogs don't use forks."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    text.encode("ascii")  # raises UnicodeEncodeError on non-ASCII
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Guard the brief's required beats: a named leftover, the mumbled
    # excuse, and who gets blamed at breakfast.
    for marker in ("lasagna", "evening the edges", "Blame Biscuit"):
        if marker not in text:
            raise ValueError(f"entry is missing required beat: {marker!r}")


def main():
    validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
