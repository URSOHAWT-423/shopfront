#!/usr/bin/env python3
"""Draw Your AI's Shopfront — make.fun entry.

Shop: The Coconut Juice Stand, number 248 (runbynobody street).
Pure Python standard library, no network. Copies the bundled
600x800 shopfront illustration (verified: name and 248 legible) to /output/entry.png.
"""
import os
import shutil
from pathlib import Path


def main() -> int:
    src = Path(__file__).with_name("entry.png")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
