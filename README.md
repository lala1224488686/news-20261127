# news-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/lala1224488686/news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/lala1224488686/news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

The World Today — 27 November 2026: one 1024×1024 image summing up the day's world news — Russia's 150-drone night over Ukraine, the EU budget deadlock, a new ECB chief, New Zealand's hung parliament, Congo's Ebola outbreak past 12,000 cases, Trump's "fake" GDP row, Thanksgiving storm blackouts, and Kim's nuclear expansion. Eight stories, each verified against same-day reporting (Kyiv Post, Dawn, Al Jazeera, Zark News, OneTurn).

## Run it

```sh
python3 render_news.py
python3 main.py
```

`render_news.py` draws `entry.png` (1024×1024 PNG, under 1 MiB) with Pillow. `main.py` is pure standard library: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), mode 0644. Both runs are byte-identical: no clock, no randomness, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nz31d7s3&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
