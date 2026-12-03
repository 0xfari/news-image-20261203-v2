# The World in One Page — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/0xfari/news-image-20261203-v2/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/0xfari/news-image-20261203-v2/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up Thursday 3 December 2026 in five stories: Kyiv, Gaza, Türkiye, chess, and Sudan. Drawn with PIL primitives only — no photos, no copied art — and copied to the output directory by `main.ts`.

## Run

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`), verifies the PNG magic bytes and the 1 MiB size limit, and logs the byte count. Two runs write byte-identical output.
