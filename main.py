import os
import shutil

base = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(base, "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
