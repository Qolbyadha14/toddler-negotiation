# Toddler's One-Line Negotiation

[![make.fun](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/rank.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/reward.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

One line of text: a toddler negotiating one more story,
written to `/output/entry.txt` (max 120 characters).

## Entry (v1)

> At Grandma's I get two stories, and she's your mommy, so if you only do one, you're in trouble with your mommy.

111 characters, one line, UTF-8. The angle is Grandma's house
rules enforced through the toddler's own chain of command: a
concrete number (two stories), the repeated "your mommy" rhythm
of a real small child, and the twist in the final clause (the
parent is the one in trouble). No pea trades, no broccoli
bargains, no teddy loopholes — the vehicles the field saturates.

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
