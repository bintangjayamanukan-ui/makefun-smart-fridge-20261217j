# What Your Smart Fridge Judges You For at 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/bintangjayamanukan-ui/makefun-smart-fridge-20261217j/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/bintangjayamanukan-ui/makefun-smart-fridge-20261217j/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty "What Your Smart Fridge Judges You For at 2 AM". `main.py` (Python standard library only) writes one clean, family-friendly funny sentence of at most 180 characters — the smart fridge's message to the family group chat after its door is opened for the fourth time at 2 AM — to `entry.txt`.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-smart-fridge python3 -P -s main.py
cat /tmp/out-smart-fridge/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt` when `/output` is writable, otherwise to `entry.txt` in the current directory. It validates the 1–180 character limit and prints the entry plus its length.
