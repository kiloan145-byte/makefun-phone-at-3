# Your Phone at 3%: A One-Line Comedy Contest

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kiloan145-byte/makefun-phone-at-3/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kiloan145-byte/makefun-phone-at-3/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

A one-line comedy entry for the make.fun bounty "Your Phone at 3%":
a single original funny sentence about a phone at 3% battery, written to
`entry.txt` as plain UTF-8 text (1–140 characters).

The rebuild swaps the original poetic breakup line for a concrete,
wasteful phone action: at 3% battery, the phone burns a whole percent
showing a pop-up ad for the one product that could have saved it.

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

Standard library only; no dependencies. The script validates the entry
(single line, 1–140 characters) before writing it and sets `entry.txt`
permissions to 644.
