#!/usr/bin/env python3
"""Generate 1024x1024 ERROR BUILD placeholder PNGs from manifest.json placeholders.

Deploy to <项目>/demo_mock/generate_media.py (ROOT = script directory).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Install Pillow: pip3 install pillow", file=sys.stderr)
    raise SystemExit(1)

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "manifest.json"
HEADLINE = "ERROR BUILD"


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    placeholders = manifest.get("placeholders") or []
    if not placeholders:
        print("No placeholders in manifest.json")
        return 0
    for entry in placeholders:
        rel = entry["file"]
        label = str(entry.get("label", "mock"))
        rgb = entry.get("rgb", [72, 72, 88])
        if not isinstance(rgb, list) or len(rgb) != 3:
            rgb = [72, 72, 88]
        dest = ROOT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        img = Image.new("RGB", (1024, 1024), tuple(int(c) for c in rgb))
        draw = ImageDraw.Draw(img)
        try:
            font_lg = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 72)
            font_sm = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 42)
        except OSError:
            font_lg = ImageFont.load_default()
            font_sm = font_lg
        draw.text((80, 400), HEADLINE, fill=(255, 255, 255), font=font_lg)
        draw.text((80, 520), label, fill=(240, 240, 240), font=font_sm)
        img.save(dest, format="PNG")
        print(f"  wrote {rel}")
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
