"""Toddler's One-Line Negotiation, v2 entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a toddler who counted the freckles on the parent's arm twice, is
still wide awake, and bills the arm for one more story.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "I counted the 14 freckles on your arm two times and I'm still "
    "wide awake, so your arm has to read me one more story."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line ever breaks the bounty gate."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must stay truly one line"
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back what the grader will read: exactly one line of text.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written entry differs from ENTRY"


if __name__ == "__main__":
    main()
