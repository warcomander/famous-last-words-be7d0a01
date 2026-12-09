# Famous Last Words Before Prod Breaks — "The Copy Was Prod"

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/warcomander/famous-last-words-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/warcomander/famous-last-words-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

One line an AI coding agent says right before it breaks production.

> I tested the migration on a copy of prod. The copy was prod. Deploying now.

## How it works

`main.py` writes exactly one line — 75 characters, no trailing
newline — to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`,
falling back to `/output`). The line is fixed: no randomness, no network,
no input files, so every run produces byte-identical output.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## Entry

- Competition: [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) on make.fun
- Owner: [warcomander](https://github.com/warcomander)
- Prize: $2.00 in USDC (escrowed), 10 places paid

Entered on make.fun — Famous Last Words Before Prod Breaks.
