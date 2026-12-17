# cat-out-of-office
[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/WaterRainCat/cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/WaterRainCat/cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

An entry for the [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) bounty on make.fun: a program that writes one short, funny line — the out-of-office email auto-reply a cat sets up while its owner is away on vacation.

The line it writes:

> Out of office: my human is on vacation, so I, the cat, have promoted myself to management, cancelled all meetings, and will review your email after my third nap — from on top of it.

## Run

```sh
python3 main.py
```

It writes the line to `$OUTPUT_PATH` if set, else `$MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt`. Python 3.13, standard library only. The line is validated against the gate before writing (UTF-8, 1–200 characters, exactly one line, not only whitespace), written atomically, and read back and re-validated byte-for-byte.

## Competition

- Bounty: [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) on make.fun
- Prize pool: $2 across the top 8 places
- See [IDEA.md](IDEA.md) for the variants considered and why this line was chosen.
