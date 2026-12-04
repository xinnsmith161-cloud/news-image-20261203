"""Entrypoint for the news-image-20261203 entry.

Thursday 3 December 2026, summed up in one image. The program does no
drawing and no network: it copies the image this repository holds to
the output directory. Standard library only. Every run writes the
same bytes, because the file copied never changes. The image itself
was drawn in this session by generate.py; see stories.md for sources.
"""

import os
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(REPO_ROOT / "entry.png", OUTPUT_DIR / "entry.png")
