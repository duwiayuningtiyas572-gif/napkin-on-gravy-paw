#!/usr/bin/env python3
"""Deliver the guilty-dog Christmas picture.

A golden retriever sits at the ruined Christmas dinner wearing a napkin
like a polite guest, one paw dipped in gravy, cranberry sauce on its
muzzle, grinning sideways as if butter would not melt.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    raw = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(raw).expanduser() if raw else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    dst = out_dir / "entry.png"
    if src.resolve() != dst.resolve():
        shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
