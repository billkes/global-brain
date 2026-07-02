#!/usr/bin/env python3
"""Audit demo_mock bundle for a Flutter tool-pack project. Exit 1 if incomplete."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_MANIFEST_KEYS = ("appName", "bundleId", "copy", "placeholders")

IMPORT_DEMO_MARKERS = (
    "list_booted_simulators",
    "pick_simulator",
    "--udid",
    '"list"',
)

IMPORT_DEMO_CANONICAL_MARKERS = (
    "terminate_app",
    "flush_prefs_daemon",
    "preferencesKeyPrefix",
    'separators=(",", ":")',
)

IMPORT_DEMO_LEGACY_PATTERNS = (
    re.compile(r'get_app_container["\'],\s*["\']booted["\']'),
    re.compile(r"get_app_container,\s*['\"]booted['\"]"),
)

GENERATE_MEDIA_MARKERS = (
    "ERROR BUILD",
    "HEADLINE",
)

GENERATE_MEDIA_LEGACY_MARKERS = (
    '"DEMO"',
    "'DEMO'",
)


def audit_generate_media(script: Path) -> list[str]:
    issues: list[str] = []
    if not script.is_file():
        issues.append("MISSING: demo_mock/generate_media.py")
        return issues

    text = script.read_text(encoding="utf-8")

    for marker in GENERATE_MEDIA_LEGACY_MARKERS:
        if marker in text:
            issues.append("LEGACY: generate_media.py 仍使用 DEMO 水印，须改为 ERROR BUILD")
            break

    for marker in GENERATE_MEDIA_MARKERS:
        if marker not in text:
            issues.append(f"MISSING: generate_media.py 缺少 ERROR BUILD 水印标记 `{marker}`")

    return issues


def audit_import_demo(script: Path) -> list[str]:
    issues: list[str] = []
    if not script.is_file():
        issues.append("MISSING: demo_mock/import_demo.py")
        return issues

    text = script.read_text(encoding="utf-8")

    for pattern in IMPORT_DEMO_LEGACY_PATTERNS:
        if pattern.search(text):
            issues.append("LEGACY: import_demo.py 仍使用 booted 硬编码，多开时会误操作")
            break

    for marker in IMPORT_DEMO_MARKERS:
        if marker not in text:
            issues.append(f"MISSING: import_demo.py 缺少多模拟器能力标记 `{marker}`")

    for marker in IMPORT_DEMO_CANONICAL_MARKERS:
        if marker not in text:
            issues.append(
                f"MISSING: import_demo.py 缺少 canonical 标记 `{marker}` "
                "(prefs 前缀 / 紧凑 JSON / terminate+cfprefsd)"
            )

    if "BootedSimulator" not in text and "booted_simulator" not in text.lower():
        issues.append("MISSING: import_demo.py 缺少 booted 设备结构/解析逻辑")

    return issues


def audit(project: Path) -> list[str]:
    issues: list[str] = []
    root = project / "demo_mock"
    manifest_path = root / "manifest.json"

    if not root.is_dir():
        issues.append("MISSING: demo_mock/ directory")
        return issues

    for script in ("generate_media.py", "import_demo.py", "audit_demo_mock.py"):
        if not (root / script).is_file():
            issues.append(f"MISSING: demo_mock/{script}")

    issues.extend(audit_import_demo(root / "import_demo.py"))
    issues.extend(audit_generate_media(root / "generate_media.py"))

    if not manifest_path.is_file():
        issues.append("MISSING: demo_mock/manifest.json")
        return issues

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        issues.append(f"INVALID: manifest.json — {exc}")
        return issues

    for key in REQUIRED_MANIFEST_KEYS:
        if key not in manifest:
            issues.append(f"MANIFEST: missing key '{key}'")

    prefix = manifest.get("preferencesKeyPrefix")
    if prefix != "flutter.":
        issues.append(
            'MANIFEST: preferencesKeyPrefix should be "flutter." '
            "(iOS shared_preferences 实际 key 为 flutter.<logicalKey>)"
        )

    placeholders = manifest.get("placeholders") or []
    ph_files = {entry.get("file") for entry in placeholders if entry.get("file")}
    copy_files = {
        item.get("from")
        for item in (manifest.get("copy") or [])
        if item.get("from")
    }

    for rel in sorted(copy_files):
        src = root / rel
        if not src.is_file():
            issues.append(f"MISSING: demo_mock/{rel}")

    for rel in sorted(ph_files):
        if rel not in copy_files:
            issues.append(f"PLACEHOLDER not in copy list: {rel}")

    json_dir = root / "json"
    if not json_dir.is_dir() or not any(json_dir.glob("*.json")):
        issues.append("MISSING: demo_mock/json/*.json")

    if placeholders and not (root / "media").is_dir():
        issues.append("MISSING: demo_mock/media/ (run generate_media.py)")

    for entry in placeholders:
        rel = entry.get("file")
        if not rel:
            continue
        dest = root / rel
        if not dest.is_file():
            issues.append(f"MISSING PNG: demo_mock/{rel} (run generate_media.py)")

    prefs = manifest.get("sharedPreferences") or {}
    if prefs.get("welcomeAccepted") is not True:
        issues.append("HINT: sharedPreferences.welcomeAccepted should be true for screenshot flow")

    if json_dir.is_dir():
        for json_path in sorted(json_dir.glob("*.json")):
            try:
                data = json.loads(json_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                issues.append(f"INVALID: {json_path.relative_to(root)} — {exc}")
                continue
            if isinstance(data, list):
                count = len(data)
                if count < 3 or count > 5:
                    issues.append(
                        f"LIST: {json_path.relative_to(root)} has {count} items "
                        "(need 3-5 for screenshot lists)"
                    )

    return issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: audit_demo_mock.py <flutter_project_dir>", file=sys.stderr)
        return 2

    project = Path(argv[1]).resolve()
    if not (project / "pubspec.yaml").is_file():
        print(f"Not a Flutter project: {project}", file=sys.stderr)
        return 2

    issues = audit(project)
    if not issues:
        print("OK: demo_mock bundle complete (import_demo multi-simulator ready)")
        return 0

    for item in issues:
        print(item)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
