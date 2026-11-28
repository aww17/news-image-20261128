import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
SOURCE = HERE / "entry.png"

if not SOURCE.is_file():
    sys.exit(f"main.py: entry.png is missing beside {HERE}; nothing copied")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
target = OUTPUT_DIR / "entry.png"
shutil.copyfile(SOURCE, target)

if SOURCE.read_bytes() != target.read_bytes():
    sys.exit(f"main.py: {target} does not match entry.png byte for byte")
