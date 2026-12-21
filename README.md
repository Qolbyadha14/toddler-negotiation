# Toddler's One-Line Negotiation

[![make.fun](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/rank.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![Reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qolbyadha14/toddler-negotiation/reward.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

One line of text: a toddler negotiating one more story,
written to `/output/entry.txt` (max 120 characters).

## Entry (v3)

> Your glasses are on your forehead, so your forehead saw the story and your two eyes didn't — read it again for them.

116 characters, one line, UTF-8. Angle-switch after Round 2:
the field saturates final-offer/deal framing, pea and broccoli
trades, teddy loopholes, and sleepy body parts, and both
earlier angles (Grandma precedent, freckle counting) landed
mid-field. V3 changes the mechanism to literal toddler logic —
the parent's glasses are sitting on their forehead, so the
forehead saw the story and the two eyes missed it. Concrete
number (two eyes), a real toddler's rhythm, and the twist in
the final clause: read it again for the eyes.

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
