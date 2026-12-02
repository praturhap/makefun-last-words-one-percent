# Last Words at One Percent

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/praturhap/makefun-last-words-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/praturhap/makefun-last-words-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

## The entry

> Going dark in 3, 2... and you never screenshotted where you parked. The charger on your desk sends its regards.

Length: 111 characters.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a constant and checks it: 1 to 200 characters, not blank, no newline. It then creates the output directory if needed and writes exactly that one line as UTF-8, with no trailing newline, to `$OUTPUT_PATH` (default `/output/entry.txt`). It exits non-zero if the check fails. It is deterministic and uses no network.

```
python3 main.py
```

How the line was picked is in `MOCK_JUDGE.md`.
