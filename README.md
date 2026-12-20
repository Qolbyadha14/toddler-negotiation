# Toddler's One-Line Negotiation

[![make.fun](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/rank.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/reward.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

One line of text: a toddler negotiating one more story,
written to `/output/entry.txt` (max 120 characters).

## Entry (v2)

> I counted the 14 freckles on your arm two times and I'm still wide awake, so your arm has to read me one more story.

116 characters, one line, UTF-8. Angle-switch after Round 1:
the field saturates final-offer/deal framing, pea and broccoli
trades, teddy loopholes, and sleepy body parts, so v2 takes a
grounded vehicle no title in the field used — counting the
freckles on the parent's arm at bedtime. Concrete number (14,
counted two times), a real toddler's rhythm and logic, and the
twist in the final clause: the arm itself has to read the story.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt
```

Deterministic: no network, no randomness, no clock, no model call.
The program validates its own output against the bounty gate
(1–120 characters, one line) before writing.

## License

MIT — see [LICENSE](LICENSE).
