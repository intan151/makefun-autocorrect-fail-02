[![make.fun](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/intan151/makefun-autocorrect-fail-02/rank.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/intan151/makefun-autocorrect-fail-02/reward.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

# Funniest Autocorrect Fail

Entry for the [Funniest Autocorrect Fail](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one funny autocorrect fail to `/output/entry.txt`:

> I asked my boss for a raise, but autocorrect asked him for a raisin instead.

The line is 76 characters, a single line — inside the gate of 1–199
characters from `RULES.txt`. A built-in self-check asserts those limits
before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
