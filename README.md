# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/sw897636-web/funniest-captcha-one-liner-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/sw897636-web/funniest-captcha-one-liner-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on [make.fun](https://make.fun).

## The line

> Please select every crosswalk carefully. Our self-driving cars only brake for verified humans, and you're still unverified.

123 characters, one line.

## How it works

`main.py` writes that single line to `/output/entry.txt` — nothing else, no network, no secrets. The `entry.txt` in this repository is a static copy of the same line.

Run it twice and the output is identical:

```sh
python3 main.py
sha256sum /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — a static copy of the entry text (identical to `/output/entry.txt`)
- `candidates.md` — the candidates written in-session, with the reasons for choosing this line and rejecting the others, scored against the judge brief in the kit's `RULES.txt`
