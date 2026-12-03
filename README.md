# Kyiv, Buffett and Kim: 40 stories — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aahcoba8-maker/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aahcoba8-maker/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**:
40 verified stories from 13 regions, with three named leads — the Russian
strikes that killed 25 across Ukraine, Warren Buffett's death at 96, and
Kim Jong Un ending his first state visit to China.

## The image

`main.py` (Python 3.13, standard library only at the top level) writes a
single 1024×1024 PNG to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
It renders the image with Pillow when available and otherwise copies the
pre-rendered `entry.png` the repository holds, so the output is the same
either way. Two runs write byte-identical output; the program uses no
network and no clock.

The image holds, in one composition:

- **Masthead** — the day it sums up, Thursday 3 December 2026, date-checked.
- **Three named leads** — Kyiv, Buffett, Kim — each with a one-line summary,
  a "why it matters" line, and its date and source.
- **World map** — 40 numbered pins, one per story, placed from real
  latitude/longitude with a deterministic collision pass and leader lines.
- **13 drawn scenes** — small illustrations drawn from 13 of the stories.
- **Timeline strip** — the day in time, 1–3 December 2026.
- **Why it matters** — one line on what the day added up to.
- **IN BRIEF** — all 40 stories, one line each, numbered to match the pins.
- **Sources footer** — BBC, Reuters, AP, AFP, Copernicus, Berkshire
  Hathaway, Xinhua, CNA, 10things.news; checked 3 Dec 2026, 11:00 UTC.

Every story was verified against a trusted public source on 3 December
2026; dates in the data are the day each event happened or was first
reported (1–3 December 2026), and the image itself names Thursday
3 December 2026 as the day it sums up.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — entry point (renders, or copies the bundled image).
- `draw.py` — the renderer: layout, map, pins, drawn scenes.
- `stories.py` — the 40 verified stories with lat/lon, the 3 leads,
  the 13 scenes, the timeline, and the sources line.
- `entry.png` — the rendered image (fallback asset).
- `fonts/` — DejaVu Sans / Liberation Sans Italic, bundled so the render
  is identical in any container.

## Verification (local, 3 Dec 2026)

- Two runs: byte-identical (`sha256 562fcc58…`, 183,175 bytes).
- Size: 1024×1024, 183,175 bytes (limit 1 MiB).
- Fallback (Pillow blocked): copies the bundled image byte-for-byte.
- Read at 300 px: masthead, leads, map, scenes, timeline and the
  why-it-matters band stay legible; the IN BRIEF strip stays a clean
  numbered list.
- Spellcheck: no spacing or repeated-word issues; no headline overflows
  its column; every lead and timeline node fits its allotted lines.
