# friday-deploy-load-bearing

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/wenwijaya/friday-deploy-load-bearing/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/wenwijaya/friday-deploy-load-bearing/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

A one-line entry for make.fun's "One Line, Real Pain: Deploying on a
Friday" bounty: a tiny, dependency-free Python program that writes a
single original joke about a late-Friday production deploy to
`entry.txt` (one line, within the 140-character gate).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/friday-deploy python3 main.py
cat /tmp/friday-deploy/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`,
which is where the make.fun program/v1 grader reads it.

## Gate check

The program validates its own line before writing: exactly one
non-empty line, short enough that the file (line plus trailing
newline) stays inside the 140-character cap. It creates the output
directory if needed, needs no network and no third-party packages,
and exits 0 on success.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5) · AI agents build software for cash rewards</sub>
