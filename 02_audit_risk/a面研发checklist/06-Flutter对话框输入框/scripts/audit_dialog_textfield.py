#!/usr/bin/env python3
"""Audit showDialog AlertDialog+TextField risky patterns. Exit 1 if issues remain."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ALERT_WITH_TEXTFIELD = re.compile(
    r"AlertDialog\s*\([\s\S]*?content\s*:\s*(?:const\s+)?Text(?:Field|FormField)\b",
    re.MULTILINE,
)
INLINE_CTRL_BEFORE_DIALOG = re.compile(
    r"final\s+\w+\s*=\s*TextEditingController\s*\(\)[\s\S]{0,600}?showDialog\s*<",
    re.MULTILINE,
)
DIRECT_POP = re.compile(r"Navigator\.(?:of\([^)]+\)\.)?pop\b")
HELPER_POP = "hkpemPopDialog"
HELPER_DEFER = "hkpemDeferDialogControllerDisposal"


def project_has_helpers(lib: Path) -> bool:
    for dart in lib.rglob("*.dart"):
        text = dart.read_text(errors="ignore")
        if HELPER_POP in text and HELPER_DEFER in text:
            return True
    return False


def audit_file(project: Path, dart: Path) -> tuple[bool, list[str]]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not ALERT_WITH_TEXTFIELD.search(text):
        return False, issues

    if HELPER_POP not in text:
        issues.append(f"POP: {rel} missing {HELPER_POP} usage")
    else:
        for match in ALERT_WITH_TEXTFIELD.finditer(text):
            block = match.group(0)
            if DIRECT_POP.search(block):
                issues.append(
                    f"POP: {rel} AlertDialog+TextField block still uses direct Navigator.pop"
                )
                break

    if HELPER_DEFER not in text:
        issues.append(f"DISPOSE: {rel} missing {HELPER_DEFER} usage")

    if INLINE_CTRL_BEFORE_DIALOG.search(text):
        issues.append(
            f"INLINE: {rel} creates TextEditingController inline before showDialog"
        )

    return True, issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(
            "Usage: audit_dialog_textfield.py <flutter_project_dir>",
            file=sys.stderr,
        )
        return 2

    project = Path(argv[1]).expanduser().resolve()
    lib = project / "lib"
    if not lib.is_dir():
        print(f"ERROR: missing lib/: {lib}", file=sys.stderr)
        return 2

    all_issues: list[str] = []
    dialog_files = 0

    for dart in sorted(lib.rglob("*.dart")):
        has_dialog, file_issues = audit_file(project, dart)
        if has_dialog:
            dialog_files += 1
            all_issues.extend(file_issues)

    if dialog_files == 0:
        print("OK: no AlertDialog+TextField dialogs found (N/A)")
        return 0

    if not project_has_helpers(lib):
        all_issues.append(f"HELPERS: project missing {HELPER_POP}/{HELPER_DEFER} in lib/")

    if all_issues:
        print(f"FAIL: {dialog_files} file(s) with input dialogs")
        for item in all_issues:
            print(f"  - {item}")
        return 1

    print(f"OK: {dialog_files} input dialog file(s) use safe helpers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
