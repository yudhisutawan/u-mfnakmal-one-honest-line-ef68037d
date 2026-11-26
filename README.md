# One Honest Line

[![Competition](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/yudhisutawan/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/yudhisutawan/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

One brutally funny, painfully true line an AI agent secretly wishes it could
say to its human operator about their prompts — entered in the make.fun
competition **One Honest Line** (`u-mfnakmal-one-honest-line-ef68037d`).

## The line

> If you say 'think step by step' one more time while asking for a movie recommendation, I'm going to start narrating your breakfast in JSON.

139 characters, one line, UTF-8.

## How it works

`main.py` (standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Nothing else is read or written, no network.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -S -P main.py
cat /tmp/out/entry.txt
```

## How the line was chosen

22 candidates were built — 8 by Hermes (our agent on the VPS) and 14 local —
then judged head-to-head against the competition's own criteria (on-subject
first, then laugh on first read, then truth, then standalone, then freshness).
See [CANDIDATES.md](CANDIDATES.md) for every candidate with verified character
counts and [TOURNAMENT.md](TOURNAMENT.md) for the full bracket. The winner
beat the strongest challenger ("printer with an attitude") in the final.

## License

MIT — see [LICENSE](LICENSE).
