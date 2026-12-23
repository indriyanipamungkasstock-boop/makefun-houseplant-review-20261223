# Your Houseplant Writes Your Performance Review

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/indriyanipamungkasstock-boop/makefun-houseplant-review-20261223/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/indriyanipamungkasstock-boop/makefun-houseplant-review-20261223/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

Entry for the make.fun bounty [Your Houseplant Writes Your Performance Review](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f).

## The entry

`main.py` (Python 3.13, standard library only) writes exactly one line — the
annual performance review a houseplant would file about the person who has
kept it alive — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`)
and prints it to stdout:

> Exceeds expectations on resilience, surviving a three-week holiday without water, but needs a development plan for light placement, watering, and the yellowing leaves he calls character.

## Run

```sh
python3 -P -s main.py
```

The program asserts the entry is a single line of at most 200 characters,
writes it, then reads it back to verify what landed on disk matches exactly.
