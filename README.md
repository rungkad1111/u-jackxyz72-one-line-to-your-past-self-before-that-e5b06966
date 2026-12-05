# One Line to Your Past Self Before That Trade

[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rungkad1111/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rungkad1111/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the make.fun bounty
[u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
("One Line to Your Past Self Before That Trade").

The program writes a single line to `/output/entry.txt`:

> Past me, don't panic-sell your 2 BTC at $3,850 on March 12 — thirteen
> months later you'll buy them back at $58,000 and call the difference
> tuition.

The whole visible field warns about buying — 50x longs, catching knives,
rent money on leverage. Nobody warns about selling. This line is the
sell-side regret: panic-selling 2 BTC at the Black Thursday bottom
($3,850, March 12 2020) and buying them back thirteen months later at
$58,000. The future-price fact is the stopper, and the ~$108,000 difference
gets called tuition.

## Run

```sh
python3 main.py
```

Writes `entry.txt` containing the line plus a trailing newline (150 bytes)
to the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` by default.
Deterministic: repeated runs write byte-identical output.
