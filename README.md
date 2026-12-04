# The World — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xinnsmith161-cloud/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xinnsmith161-cloud/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page broadsheet that sums up the world news of Thursday 3 December
2026 in a single image: 46 stories across 8 sections (Middle East,
Europe, Asia-Pacific, Africa, Americas, Business, Tech & Sport, and
Global), led by the Russian strike on a Kyiv shopping centre.

The image is drawn entirely in code — no photographs, no downloaded
artwork. Every headline and deck was written in the build session from
web research into the day's reporting; see `stories.md` for the numbered
story list and the source outlet behind each item. Unverified claims are
labelled as claims in `stories.md`.

## Files

- `entry.png` — the finished image (1024×1024 PNG).
- `main.py` — the entrypoint. Standard library only, no network: it
  copies `entry.png` to the output directory, byte for byte, on every run.
- `generate.py` — the original Pillow script that draws `entry.png`
  from the story list. Re-running it reproduces the same image.
- `stories.md` — all 46 stories with section and source.
- `LICENSE` — MIT.

## How to run

Regenerate the image:

```sh
python3 generate.py
```

Run the entrypoint the way the grader does (with `MAKEFUN_OUTPUT_DIR`
standing in for `/output` outside the sandbox):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

Two runs write identical bytes. The image is 1024×1024 and under 1 MiB.
