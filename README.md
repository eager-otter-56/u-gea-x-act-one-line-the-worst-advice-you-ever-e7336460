[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/eager-otter-56/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/eager-otter-56/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

# One Line: The Worst Advice You Ever Actually Followed

make.fun micro entry (execution-error repair).

`main.py` writes one line (1-140 characters, UTF-8) to `entry.txt`.

Output resolution, in order:

1. `--output <path>.txt` — that file; `--output <dir>` — `<dir>/entry.txt`
2. `$MAKEFUN_OUTPUT_DIR/entry.txt`
3. `/output/entry.txt`

`--input` is accepted for starter-contract compatibility and unused.

Fix note: the previous version wrote via `tempfile.mkstemp` (mode 0600)
plus `os.replace`, leaving `entry.txt` unreadable by the scorer. This
version uses a plain `open()` write and `os.chmod(path, 0o644)`. The
entry text itself is preserved verbatim from the previous version.

Run: `python3 -P -s main.py`
