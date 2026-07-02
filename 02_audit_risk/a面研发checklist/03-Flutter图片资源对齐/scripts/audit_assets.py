#!/usr/bin/env python3
"""Audit Flutter raster assets vs lib/test/JSON seed references. Exit 1 if misaligned."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RASTER = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
CONST_HINTS = ("constants", "asset_vault", "app_constants")
ASSET_RE = re.compile(r"['\"](assets/[^'\"]+\.(?:png|jpg|jpeg|webp|svg))['\"]")
CONST_RE = re.compile(
    r"static const String (\w+)\s*=\s*['\"](assets/[^'\"]+\.(?:png|jpg|jpeg|webp|svg))['\"]"
)
JSON_ASSET_KEY_RE = re.compile(
    r"(?:Asset|Photo|Path|Thumbnail|Cover|RelativePath)",
    re.I,
)


def is_const_file(path: Path) -> bool:
    name = path.name.lower()
    return any(h in name for h in CONST_HINTS)


def disk_assets(project: Path) -> set[str]:
    out: set[str] = set()
    assets = project / "assets"
    if not assets.is_dir():
        return out
    for p in assets.rglob("*"):
        if p.suffix.lower() in RASTER:
            out.add("assets/" + str(p.relative_to(assets)).replace("\\", "/"))
    return out


def json_seed_assets(project: Path) -> set[str]:
    """Paths referenced from ``assets/**/*.json`` (tutorial/entity seed files)."""
    out: set[str] = set()
    assets = project / "assets"
    if not assets.is_dir():
        return out
    for jp in assets.rglob("*.json"):
        try:
            data = json.loads(jp.read_text(encoding="utf-8", errors="ignore"))
        except (json.JSONDecodeError, OSError):
            continue
        out |= _walk_json_asset_paths(data)
    return out


def _walk_json_asset_paths(node: object) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        for key, val in node.items():
            if isinstance(val, str) and JSON_ASSET_KEY_RE.search(key):
                if val.startswith("assets/") and val.split(".")[-1].lower() in {
                    "png",
                    "jpg",
                    "jpeg",
                    "webp",
                    "svg",
                }:
                    found.add(val)
            found |= _walk_json_asset_paths(val)
    elif isinstance(node, list):
        for item in node:
            found |= _walk_json_asset_paths(item)
    return found


def collect_dart_references(project: Path) -> set[str]:
    files = list((project / "lib").rglob("*.dart"))
    test = project / "test"
    if test.is_dir():
        files.extend(test.rglob("*.dart"))

    all_text = {str(f): f.read_text(errors="ignore") for f in files}
    combined = "\n".join(all_text.values())
    referenced: set[str] = set()

    path_to_const: dict[str, tuple[str | None, str]] = {}
    for f, text in all_text.items():
        cls_m = re.search(r"class\s+(\w+)", text)
        cls = cls_m.group(1) if cls_m else None
        for cn, path in CONST_RE.findall(text):
            path_to_const[path] = (cls, cn)

    for path in set(ASSET_RE.findall(combined)):
        info = path_to_const.get(path)
        if not info:
            if path in combined:
                for f, text in all_text.items():
                    if not is_const_file(Path(f)) and path in text:
                        referenced.add(path)
                        break
                else:
                    if combined.count(path) > 1:
                        referenced.add(path)
            continue
        cls, cn = info
        for f, text in all_text.items():
            if is_const_file(Path(f)):
                continue
            if cls and re.search(rf"\b{re.escape(cls)}\.{re.escape(cn)}\b", text):
                referenced.add(path)
                break
        if path not in referenced and combined.count(path) > 1:
            referenced.add(path)

    return referenced


def collect_references(project: Path) -> set[str]:
    return collect_dart_references(project) | json_seed_assets(project)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: audit_assets.py <flutter_project_dir>", file=sys.stderr)
        return 2

    project = Path(argv[1]).expanduser().resolve()
    disk = disk_assets(project)
    refs = collect_references(project)
    seed_only = json_seed_assets(project)
    unused = sorted(disk - refs)
    missing = sorted(refs - disk)

    print(f"project: {project.name}")
    print(f"disk={len(disk)} referenced={len(refs)} json_seed={len(seed_only)}")

    if unused:
        print(f"\nUNUSED ({len(unused)}):")
        for p in unused:
            print(f"  {p}")

    if missing:
        print(f"\nMISSING ({len(missing)}):")
        for p in missing:
            print(f"  {p}")

    if unused or missing:
        return 1
    print("OK: aligned")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
