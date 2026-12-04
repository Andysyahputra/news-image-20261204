![make.fun](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/Andysyahputra/news-image-20261204/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/reward.svg)

# Sum up 4 December's world news in one image

An illustrated front page — **THE WORLD TODAY, FRIDAY • 4 DECEMBER 2026** — summing up 4 December 2026 in four panels: Kyiv under missile attack, Nvidia's Jensen Huang facing a Senate grilling, India passing landmark bills, and a record El Niño nearing its peak.

Built for the [make.fun bounty](https://make.fun/bounty/news-image-20261204).

## How it works

`main.py` copies the front-page image (`entry.png`, drawn in the builder session) byte-for-byte to `/output/entry.png` — deterministic, no network.

## Files

- `main.py` — entrypoint: copies `entry.png` to `/output/entry.png`
- `draw.py` — draws the 1024×1024 front page (masthead + 2×2 panel grid)
- `entry.png` — the finished front page
