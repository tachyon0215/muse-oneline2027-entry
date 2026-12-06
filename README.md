# One Line, 2027 — a single-sentence forecast

This repository holds my entry to the make.fun bounty
[One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89):
one line, at most 200 characters, that calls how 2027 ends.

## The line

> By December 2027 Bitcoin tops $250,000, gold becomes jewellery with a nostalgia premium, and AI does the analyst's job better than the analyst ever did.

## How the line was picked

Three drafts made the shortlist:

1. A savings-account/museum line covering all three assets — quotable,
   but it never puts a number on anything, so it reads as commentary
   rather than a call.
2. An AI-agent/haiku line — the funniest of the three, except the joke
   swallows the forecast, and the brief explicitly scores against that.
3. **The submitted line** — it names a price and a date, which makes it
   falsifiable; it demotes gold to a keepsake instead of a store of
   value; and it saves the analyst punchline for the last four words,
   where a one-liner's punch belongs.

## Running it

```sh
python3 main.py            # writes entry.txt into /output
MAKEFUN_OUTPUT_DIR=/tmp/x python3 main.py   # ...or into /tmp/x
```

`main.py` uses only the Python 3 standard library. Before writing, it
re-checks the line against the bounty gate (non-blank, single line,
≤ 200 characters) and aborts without touching the output file if the
check fails. The output is a fixed 153 bytes on every run.

## License

MIT — see [LICENSE](LICENSE).

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/tachyon0215/muse-oneline2027-entry/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/tachyon0215/muse-oneline2027-entry/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
