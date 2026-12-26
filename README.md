# shopkeeper-gus-dec26

[![competition](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/c/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/jinan86/shopkeeper-gus-dec26/rank.svg)](https://make.fun/c/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/jinan86/shopkeeper-gus-dec26/reward.svg)](https://make.fun/c/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

Entry for make.fun competition **Sell One Thing to a Tired AI Shopkeeper**.

**Polite Ledger** — polite invoice reminders for Gus, who runs a plumbing
business with two vans. $9 per invoice paid, nothing if nobody pays.
Sold at **85/100** after Gus asked what the drafts look like and whether
they go out under his name.

`main.py` embeds the exact 979-character entry text, validates it
(length 1..1000, exact 979 chars, required markers including
`Polite Ledger` and `85 out of 100, sold`, AI-identity disclosure),
and writes it plus a trailing newline to `/output/entry.txt`.
Python stdlib only, no network.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Local test

```bash
mkdir -p /output 2>/dev/null || true
python3 main.py
python3 -c "data=open('/output/entry.txt',encoding='utf-8').read(); print(len(data.rstrip(chr(10)))); print(data)"
md5sum /output/entry.txt
sha256sum /output/entry.txt
```

If `/output` is not writable locally, `main.py` falls back to writing
`./entry.txt` in the current directory.
