"""Toddler's One-Line Negotiation — entry v3.

Writes one line (max 120 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, so the
entry can be tested locally without touching /output.

Angle-switch after Round 2: v1 (Grandma precedent) and v2
(freckle counting) both landed mid-field, so v3 changes the
negotiation mechanism entirely — literal toddler logic about
where the parent's glasses are sitting. A title scan of the
field found the glasses and forehead vehicles untouched while
final-offer framing, pea/broccoli trades, teddy loopholes and
sleepy body parts saturate the titles.

Judged against the published criteria: on-subject (one more
story), real toddler logic (the forehead saw it, the eyes
didn't), the joke lands in one read, the vehicle is fresh
against the field, and the line stays one line at 116 of the
120 characters, with the twist in the final clause.
"""

import os

ENTRY = (
    "Your glasses are on your forehead, so your forehead saw "
    "the story and your two eyes didn't — read it again for them."
)

MAX_CHARS = 120


def validate(text):
    """Check the entry against the bounty gate before writing."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) < 1:
        raise ValueError("entry is empty, gate starts at 1 character")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay truly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == text + "\n", "read-back does not match entry"
    assert len(written.rstrip("\n")) == len(text)


if __name__ == "__main__":
    main()
