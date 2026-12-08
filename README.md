# Funniest CAPTCHA One-Liner — "You clicked 'I'm not a robot' in 0.3 seconds..."

[![Funniest CAPTCHA One-Liner](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/epanpai/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/epanpai/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun.

## The entry

One line a CAPTCHA challenge says to the human proving they are not a robot (131 characters):

> You clicked 'I'm not a robot' in 0.3 seconds. Suspiciously fast, human. Now stand here patiently while I pretend to think about it.

It is written in the machine's own voice: suspicious of the too-fast click, faintly smug about its little bit of power, and politely performing deliberation it does not need. The joke's beats: the machine notices the 0.3-second click, orders the human to stand and wait, and then admits it is only pretending to think — the human waits on a performance. No traffic lights, no bicycles: the angle is the checkbox itself as a suspicious little bouncer.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed line to `/output/entry.txt` — 131 characters, inside the 1–200 character gate. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
