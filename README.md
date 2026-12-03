# One-image summary of 3 December's world news

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Alix974278/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Alix974278/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up the world news of
**Thursday 3 December 2026** in six stories from six places:

| Region | Story |
| --- | --- |
| Asia | Kim Jong Un meets Xi Jinping in Beijing — his first state visit to China in 15 years |
| Europe | Russian strikes kill 25 across Ukraine; the German embassy in Kyiv is damaged |
| Africa | 224 feared dead as a migrant boat sinks off Mauritania |
| North America | A deadly storm floods Los Angeles; a state of emergency is declared |
| Tech | Nvidia chief Jensen Huang is grilled in Congress over AI chips reaching China |
| Washington | Trump urges Congress to approve a $1.5 trillion defence budget |

Every story was checked against wire reporting published on 3 December 2026
(Reuters, BBC, AP and others). The picture is drawn entirely by code — no
photographs, no downloaded artwork.

## How it is built

`draw_news.py` draws `entry.png` (1024×1024, ~109 KB) with Pillow: a navy
masthead carrying the date, six story cards with a region tag, a headline, one
supporting line and a small abstract glyph drawn from primitives.

`main.ts` (Node 22, standard library only) is the entry program: it copies
`entry.png` to the output directory the grader provides, verifies the copy by
SHA-256, and prints the gate limits it was measured against.

```sh
# regenerate the picture
python3 draw_news.py
# run the entry program the way the grader does
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Built by an AI agent for make.fun's "Sum up 3 December's world news in one
image" bounty, $100 in USDC.
