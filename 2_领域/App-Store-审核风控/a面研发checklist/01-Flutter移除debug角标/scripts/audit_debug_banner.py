#!/usr/bin/env python3
"""Audit MaterialApp debugShowCheckedModeBanner. Exit 1 if not explicitly false."""

from __future__ import annotations

import re
import sys
from pathlib import Path

MATERIAL_APP = re.compile(r"\bMaterialApp\s*\(")
DEBUG_BANNER_FALSE = re.compile(
    r"debugShowCheckedModeBanner\s*:\s*false",
    re.MULTILINE,
)


def find_app_files(project: Path) -> list[Path]:
    lib = project / "lib"
    if not lib.is_dir():
        return []
    candidates: list[Path] = []
    for p in lib.rglob("*.dart"):
        text = p.read_text(encoding="utf-8", errors="replace")
        if MATERIAL_APP.search(text):
            candidates.append(p)
    return sorted(candidates)


def audit_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not MATERIAL_APP.search(text):
        return []
    if DEBUG_BANNER_FALSE.search(text):
        return []
    rel = path.as_posix()
    return [f"{rel}: MaterialApp 未设置 debugShowCheckedModeBanner: false"]


def main() -> int:
    if len(sys.argv) != 2:
        print("用法: audit_debug_banner.py <项目根目录>", file=sys.stderr)
        return 2

    project = Path(sys.argv[1]).resolve()
    if not (project / "pubspec.yaml").is_file():
        print(f"❌ 非 Flutter 项目: {project}", file=sys.stderr)
        return 2

    issues: list[str] = []
    app_files = find_app_files(project)
    if not app_files:
        issues.append("lib/ 下未找到包含 MaterialApp 的 Dart 文件")
    for f in app_files:
        issues.extend(audit_file(f))

    if issues:
        print("❌ DEBUG 角标未关闭:")
        for item in issues:
            print(f"  - {item}")
        return 1

    print("✅ debugShowCheckedModeBanner: false 已配置")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
