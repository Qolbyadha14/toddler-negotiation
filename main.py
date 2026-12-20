#!/usr/bin/env python3
"""Toddler's One-Line Negotiation (make.fun).

Writes exactly one line of text (max 120 characters) to
/output/entry.txt, per the bounty gate. The line is spoken by a
toddler negotiating one more story. It avoids the field's
saturated vehicles (pea and broccoli trades, teddy and bear
loopholes, body parts that are not sleepy, final offers) and
uses a grounded, nearly untouched one instead: Grandma's house
rules, enforced by the toddler's own chain of command.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "At Grandma's I get two stories, and she's your mommy, "
    "so if you only do one, you're in trouble with your mommy."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-120 characters, not only white space.
    The judge also wants it truly one line, so reject newlines
    too. The entry above is 111 characters: nearly the full
    budget, with a concrete number (two stories), a real toddler
    rhythm (the repeated "your mommy"), and the twist saved for
    the final clause (the parent is the one in trouble).
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 120, f"entry is {len(entry)} chars, gate is 1-120"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
