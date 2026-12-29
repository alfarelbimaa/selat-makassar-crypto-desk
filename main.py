"""Sandbox entrypoint: copy PREDICTED.json from /bot to /output.

The live bot is python/main.py; it runs on the entrant's own machine.
Nothing else written here is scored.
"""
import os
import shutil
from pathlib import Path

BOT_DIR = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    src = BOT_DIR / "PREDICTED.json"
    dst = OUTPUT_DIR / "PREDICTED.json"
    shutil.copyfile(src, dst)
    print(f"copied {src} -> {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
