#!/usr/bin/env python3
"""Ship the pre-rendered entry image to /output/entry.png (stdlib only)."""
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().with_name("entry.png")
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
