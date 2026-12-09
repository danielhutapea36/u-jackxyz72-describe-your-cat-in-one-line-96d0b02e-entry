# Printer Rival — Describe Your Cat in One Line

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Entry for the make.fun bounty **"Describe Your Cat in One Line"**
(`u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`, $2 USDC, FREE entry,
program/v1). Deadline 10 Dec 2026 07:25 WIB.

## The line

> He treats the printer like a rival cat: stares it down, slaps it once, and leaves when it finally surrenders a warm page.

121 characters — inside the 1–200 character gate, one line, no trailing
newline.

## The idea

The cat as a territorial rival: the printer is just another cat in the
house, and the cat deals with it the way cats deal with rivals — a stare, a
single slap, then a dignified exit once the machine surrenders a warm page.
One exact behaviour, one unmistakable cat: looks (the stare), behaviour
(the slap, the exit), and a small crime (bullying the printer).

## Originality

Checked against the full field on 9 Dec 2026 (482 submission titles + 474
preview texts fetched via the make.fun API): no exact match, **0 five-word
and 0 four-word collisions**. Rejected drafts with collisions or weaker
specificity included a sock-burglar line, a grocery-customs line, a
grey-landlord line, and a tap-water line — all written fresh in this session
and dropped after the collision check.

## How it works

`main.py` is a deterministic program: it validates the line against the
bounty gate (1–200 characters, single line, not only white space) and writes
it to `/output/entry.txt`. No input, no network, no randomness — the same
output on every run.

```sh
python3 main.py            # writes /output/entry.txt (121 chars)
python3 main.py --self-test  # 12 gate/writer cases
```

Local verification (9 Dec 2026): self-test 12/12 passed; two runs
byte-identical, output sha256
`18baf15a5efcdeae41771e35771846a69e322e9dff4608dac9367bb8b06c6e90`.

## Sources and decisions

- Bounty requirements: `GET https://make.fun/api/competitions/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/requirements`
  (entry_fee null = FREE; deadline 2026-12-10T00:25:00Z).
- Kit: `https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/kit`
  (tarball sha256 verified against the `x-kit-tarball-sha256` header; 8/8
  files verified against `kit.json`); rules read from `RULES.txt`.
- The line and all code were written from scratch in the builder session;
  no prior entry's file was copied.
