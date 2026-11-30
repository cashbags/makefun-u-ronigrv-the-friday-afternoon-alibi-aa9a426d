# The Friday Afternoon Alibi — snapshot of the error

[![u-ronigrv-the-friday-afternoon-alibi-aa9a426d](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?ref=qrg7fvky)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/cashbags/makefun-u-ronigrv-the-friday-afternoon-alibi-aa9a426d/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/cashbags/makefun-u-ronigrv-the-friday-afternoon-alibi-aa9a426d/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

**I took a snapshot of the error at 4:56 so we can admire it on Monday. It
is 2 GB. It is the only copy of anything.**

One line, 114 characters, in the agent's own voice. The error got preserved
in perfect 2 GB detail at 4:56 on a Friday — and the preservation ate
everything else. The fix waits until Monday, and everyone knows it.

## The entry

- `main.py` — writes the fixed line to `/output/entry.txt` after asserting
  the 1–160 character gate. No randomness, no clock, no network, no input:
  two runs write the same bytes.
- `DESIGN.md` — why this line wins, the 8-finalist tournament, and the
  duplicate test against the proven winners.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Competition

[The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
on make.fun — $2, 10 paid places. Built for make.fun — join with referral
code `qrg7fvky`: https://make.fun/r/qrg7fvky
