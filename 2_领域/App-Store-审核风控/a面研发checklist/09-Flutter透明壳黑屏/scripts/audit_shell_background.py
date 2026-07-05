#!/usr/bin/env python3
"""Audit main shell IndexedStack + transparent Scaffold missing surface underlay."""

from __future__ import annotations

import re
import sys
from pathlib import Path

TRANSPARENT_SCAFFOLD = re.compile(
    r"Scaffold\s*\([\s\S]*?backgroundColor\s*:\s*Colors\.transparent",
    re.MULTILINE,
)
GLOBAL_BACKGROUND = re.compile(
    r"\b(?:TrgiuGlobalBackground|GlobalBackground|\w*GlobalBackground)\s*\(",
)
SURFACE_COLORED_BOX = re.compile(
    r"ColoredBox\s*\(\s*color\s*:\s*Theme\.of\(context\)\.colorScheme\.surface\s*\)",
)
COLORED_BOX_SURFACE = re.compile(
    r"ColoredBox\s*\([^)]*color\s*:\s*[^,)]+surface",
    re.MULTILINE,
)
SHELL_WRAPPER_CALL = re.compile(
    r"\b(\w*(?:GlobalBackground|ShellBackground))\s*\(",
)


def is_shell_file(text: str) -> bool:
    if "IndexedStack" not in text:
        return False
    return "BottomNavigationBar" in text or "NavigationBar" in text


def _wrapper_class_has_surface(lib: Path, wrapper_name: str) -> bool:
    class_pat = re.compile(rf"class\s+{re.escape(wrapper_name)}\b")
    for dart in lib.rglob("*.dart"):
        text = dart.read_text(errors="ignore")
        if not class_pat.search(text):
            continue
        if COLORED_BOX_SURFACE.search(text):
            return True
    return False


def has_surface_underlay(text: str, lib: Path) -> bool:
    if GLOBAL_BACKGROUND.search(text):
        return True
    if SURFACE_COLORED_BOX.search(text):
        return True
    if COLORED_BOX_SURFACE.search(text):
        return True
    for match in SHELL_WRAPPER_CALL.finditer(text):
        if _wrapper_class_has_surface(lib, match.group(1)):
            return True
    return False


def audit_file(project: Path, lib: Path, dart: Path) -> list[str]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not is_shell_file(text):
        return issues

    if not TRANSPARENT_SCAFFOLD.search(text):
        issues.append(f"SHELL: {rel} main shell should use transparent Scaffold on tabs stack")
        return issues

    if not has_surface_underlay(text, lib):
        issues.append(
            f"SHELL: {rel} transparent shell missing GlobalBackground or "
            "ColoredBox(color: Theme.of(context).colorScheme.surface)"
        )

    return issues


def main(argv: list[str]) -> int:
    if len(sys.argv) != 2:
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
        text = dart.read_text(errors="ignore")
        if is_shell_file(text):
            shell_files += 1
            all_issues.extend(audit_file(project, lib, dart))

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
