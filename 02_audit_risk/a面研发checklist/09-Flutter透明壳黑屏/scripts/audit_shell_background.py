#!/usr/bin/env python3
"""Audit main shell IndexedStack + transparent Scaffold missing surface underlay."""

from __future__ import annotations

import re
import sys
from pathlib import Path

SHELL_FILE_HINT = re.compile(
    r"IndexedStack|BottomNavigationBar|NavigationBar",
    re.MULTILINE,
)
TRANSPARENT_SCAFFOLD = re.compile(
    r"Scaffold\s*\([\s\S]*?backgroundColor\s*:\s*Colors\.transparent",
    re.MULTILINE,
)
GLOBAL_BACKGROUND = re.compile(
    r"\b(?:TrgiuGlobalBackground|GlobalBackground)\s*\(",
)
SURFACE_COLORED_BOX = re.compile(
    r"ColoredBox\s*\(\s*color\s*:\s*Theme\.of\(context\)\.colorScheme\.surface\s*\)",
)


def is_shell_file(text: str) -> bool:
    if "IndexedStack" not in text:
        return False
    return "BottomNavigationBar" in text or "NavigationBar" in text


def has_surface_underlay(text: str) -> bool:
    if GLOBAL_BACKGROUND.search(text):
        return True
    if SURFACE_COLORED_BOX.search(text):
        return True
    return False


def audit_file(project: Path, dart: Path) -> list[str]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not is_shell_file(text):
        return issues

    if not TRANSPARENT_SCAFFOLD.search(text):
        issues.append(f"SHELL: {rel} main shell should use transparent Scaffold on tabs stack")
        return issues

    if not has_surface_underlay(text):
        issues.append(
            f"SHELL: {rel} transparent shell missing GlobalBackground or "
            "ColoredBox(color: Theme.of(context).colorScheme.surface)"
        )

    return issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(
            "Usage: audit_shell_background.py <flutter_project_dir>",
            file=sys.stderr,
        )
        return 2

    project = Path(argv[1]).expanduser().resolve()
    lib = project / "lib"
    if not lib.is_dir():
        print(f"ERROR: missing lib/: {lib}", file=sys.stderr)
        return 2

    all_issues: list[str] = []
    shell_files = 0

    for dart in sorted(lib.rglob("*.dart")):
        file_issues = audit_file(project, dart)
        if is_shell_file(dart.read_text(errors="ignore")):
            shell_files += 1
            all_issues.extend(file_issues)

    if shell_files == 0:
        print("OK: no IndexedStack+BottomNav shell found (N/A)")
        return 0

    if all_issues:
        print(f"FAIL: {shell_files} shell file(s)")
        for item in all_issues:
            print(f"  - {item}")
        return 1

    print(f"OK: {shell_files} shell file(s) have surface underlay for transparent tabs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
