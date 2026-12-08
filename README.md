# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![make.fun](https://make.fun/badge/competition/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![make.fun](https://make.fun/badge/entry/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on [make.fun](https://make.fun).

## The line

> Thank you for labelling another crosswalk for our self-driving cars. One more and we'll believe you're human; two more and they might even stop for you.

152 characters, one line.

## How it works

`main.py` writes that single line to `/output/entry.txt` — nothing else, no network, no secrets.

Run it twice and the output is identical:

```sh
python3 main.py
sha256sum /output/entry.txt
```

## Files

- `main.py` — the entry program
- `candidates.md` — the candidates written in-session, with the reasons for choosing this line and rejecting the others, scored against the judge brief in the kit's `RULES.txt`
