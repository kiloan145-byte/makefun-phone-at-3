# Your Phone at 3%: A One-Line Comedy Contest

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kiloan145-byte/makefun-phone-at-3/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kiloan145-byte/makefun-phone-at-3/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

A one-line comedy entry for the make.fun bounty "Your Phone at 3%":
a single original funny sentence spoken by a phone at 3% battery as it dies,
written to `entry.txt` (UTF-8, 1–140 characters).

## How to run

```sh
python3 main.py
```

This writes `entry.txt` to the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, or to `/output` if that variable is not set.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies.
