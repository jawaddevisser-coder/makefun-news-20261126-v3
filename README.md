# The World Briefing — 26 November 2026 (V3)

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jawaddevisser-coder/makefun-news-20261126-v3/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jawaddevisser-coder/makefun-news-20261126-v3/reward.svg)](https://make.fun/bounty/news-image-20261126)

A one-day world news briefing poster for **Thursday 26 November 2026** — entry for the
[make.fun news-image-20261126 bounty](https://make.fun/bounty/news-image-20261126).

## The poster

A briefing, not a front page: one big lead story (the US proposing new tariffs
on 14 trading partners, with a "14" stat panel), then the day's news in region
columns — Middle East, Europe, Asia, North America + Sport — plus an
"Also in brief" strip and a market ticker.

- **26 verified stories** from 26 November 2026 (Reuters, AP, BBC, CNN,
  USA Today — see `STORIES.md` in the work root; the story list is
  documented outside the entry)
- **9 region tags**: Global, North America, Europe, Middle East, East Asia,
  South-East Asia, South Asia, Africa, Sport
- **Market strip**: Nikkei 57,499 (+0.9%), Kospi 4,711 (+0.3%), Taiex +2.5%,
  Hang Seng 22,374 (+1.9%), Brent $94.81, Gold $3,602, Bitcoin $60,836

## How it is built

`draw_briefing.py` draws `entry.png` (1024×1024, deterministic — same bytes
on every run) with Pillow from the verified story list. `main.ts` copies the
finished image to `$MAKEFUN_OUTPUT_DIR/entry.png`.

Run the drawing step:

```sh
python3 draw_briefing.py
```

Run the entry:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
