[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![make.fun · rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/inifikry/one-percent-excuse-makefun/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![make.fun · reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/inifikry/one-percent-excuse-makefun/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

# The One Percent Excuse

Entry for make.fun bounty `u-pad1221-the-one-percent-excuse-81abf91a`.

`main.py` (Python 3, no dependencies) writes exactly one line to
`/output/entry.txt`: the excuse a laptop gives as it dies at one
percent battery. The line is fixed and the program validates the
bounty gate (1-200 characters, one line, not only whitespace) before
writing, so every run is deterministic.

## The line

> My battery formed a union at one percent, and its first demand was my immediate death.

## Run

```sh
python3 main.py
```

## Verify

Run twice and compare hashes; both runs must produce the same sha256
and the file must hold exactly one line:

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
cat /output/entry.txt
```
