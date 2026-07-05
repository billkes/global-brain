#!/usr/bin/env python3
"""Install Agent-generated PNGs into Flutter assets from image_prompts.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

TARGET_SIZE = (1024, 1024)


def main(argv: list[str]) -> int:
    args = argv[1:]
    force = False
    if args and args[0] == "--force":
        force = True
        args = args[1:]

    if len(args) != 2:
        print(
            "Usage: install_generated.py [--force] <flutter_project_dir> <generated_assets_dir>",
            file=sys.stderr,
        )
        return 2

    project = Path(args[0]).expanduser().resolve()
    src_dir = Path(args[1]).expanduser().resolve()
    manifest_path = project / "image_prompts.json"
    if not manifest_path.is_file():
        print(f"missing {manifest_path}", file=sys.stderr)
        return 1

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    count = 0
    for entry in data.get("entries", []):
        if entry.get("skipped"):
            continue
        rel = entry["path"]
        basename = Path(rel).name
        src = src_dir / basename
        if not src.is_file():
            print(f"skip (no source): {basename}", file=sys.stderr)
            continue
        dst = project / rel
        if dst.is_file() and not force:
            print(f"skip (exists, use --force): {rel}", file=sys.stderr)
            continue
        img = Image.open(src).convert("RGB")
        if img.size != TARGET_SIZE:
            img = img.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        img.save(dst, format="PNG", optimize=False)
        print(f"wrote {rel}")
        count += 1

    print(f"installed {count} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
