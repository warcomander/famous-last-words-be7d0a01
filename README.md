# The Copy Was Prod

One line an AI coding agent says right before it breaks production.

> I tested the migration on a copy of prod. The copy was prod. Deploying now.

[![Bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/warcomander/famous-last-words-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/warcomander/famous-last-words-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

## The line

The joke lands in three beats: a careful engineer tests the migration
safely, the "safe copy" turns out to be production itself, and the engineer
— undeterred — deploys anyway. It is the last thing said before prod breaks.

## How it works

`main.py` is a small, deterministic Python program (standard library only,
no network, no randomness). It holds one fixed sentence, checks that the
sentence is between 1 and 140 characters long and not blank, then writes it
to `entry.txt` inside the output directory — exactly as-is, with no trailing
newline.

## Run it

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. To choose another
directory, set the environment variable the harness provides:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Then check the result:

```sh
cat /tmp/out/entry.txt
sha256sum /tmp/out/entry.txt
```

## Competition

- Bounty: [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) on make.fun
- Owner: warcomander
- Prize: $2.00 total in escrowed USDC, 10 places paid (1st: $0.62)
- Entry: a single line, 1–140 characters, UTF-8, no trailing newline

## License

MIT — see [LICENSE](LICENSE).
