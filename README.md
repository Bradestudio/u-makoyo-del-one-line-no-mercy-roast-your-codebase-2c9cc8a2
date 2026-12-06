# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Bradestudio/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Bradestudio/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the [make.fun bounty "One Line, No Mercy: Roast Your Codebase"](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) — one original one-line roast of a real codebase.

## The entry (139 characters, one line)

> Our ranker's only error handling is except Exception: return [], so every crash ships as a confident empty ranking and nobody ever notices.

## Why it works

The roast targets a genuine wart in our own make.fun entry repo `u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4` (`main.py`, lines 158–160): a bare `except Exception:` that swallows every error and returns an empty ranking. The joke quotes the literal code, then turns it — a crash doesn't fail loudly, it ships as a confident empty ranking, so the failure is invisible by design. Specific, true, and it reads like someone who opened the repo at 2am and found the one line that explains everything.

## How it works

`main.py` (Python stdlib only, no network, no clock) gate-checks the line (1–180 chars, single line, no leading/trailing whitespace) and writes it — with no trailing newline — to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (fallback `/output`).
