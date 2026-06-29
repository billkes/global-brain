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
POP_HELPER_NAME = re.compile(r"void\s+(\w*Pop\w*Dialog\w*)\s*\(")
DEFER_HELPER_NAME = re.compile(
    r"void\s+(\w*Defer\w*(?:Controller|Disposal)\w*)\s*\(",
)
CANONICAL_POP = "hkpemPopDialog"
CANONICAL_DEFER = "hkpemDeferDialogControllerDisposal"


def _function_snippet(text: str, name: str) -> str:
    match = re.search(rf"void\s+{re.escape(name)}\s*\([^)]*\)\s*\{{", text)
    if not match:
        return ""
    start = match.end() - 1
    depth = 0
    for index in range(start, len(text)):
        char = text[index]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[match.start() : index + 1]
    return text[match.start() : match.start() + 1200]


def _is_pop_helper(body: str, file_text: str) -> bool:
    if "addPostFrameCallback" not in body or ".pop" not in body:
        return False
    if "unfocus" in body or "FocusManager" in body:
        return True
    for call in re.findall(r"\b(\w+)\s*\(\s*context\b", body):
        if call == "context":
            continue
        callee = _function_snippet(file_text, call)
        if callee and ("unfocus" in callee or "FocusManager" in callee):
            return True
    return False


def _is_defer_helper(body: str) -> bool:
    return (
        "AnimationStatus.dismissed" in body
        and ".dispose()" in body
    )


def discover_dialog_helpers(lib: Path) -> tuple[str | None, str | None]:
    pop_name: str | None = None
    defer_name: str | None = None

    for dart in lib.rglob("*.dart"):
        text = dart.read_text(errors="ignore")

        if pop_name is None:
            for match in POP_HELPER_NAME.finditer(text):
                name = match.group(1)
                if _is_pop_helper(_function_snippet(text, name), text):
                    pop_name = name
                    break

        if defer_name is None:
            for match in DEFER_HELPER_NAME.finditer(text):
                name = match.group(1)
                if _is_defer_helper(_function_snippet(text, name)):
                    defer_name = name
                    break

        if pop_name and defer_name:
            break

    return pop_name, defer_name


def audit_file(
    project: Path,
    dart: Path,
    pop_helper: str | None,
    defer_helper: str | None,
) -> tuple[bool, list[str]]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not ALERT_WITH_TEXTFIELD.search(text):
        return False, issues

    if not pop_helper or pop_helper not in text:
        label = pop_helper or CANONICAL_POP
        issues.append(f"POP: {rel} missing {label} usage")
    else:
        for match in ALERT_WITH_TEXTFIELD.finditer(text):
            block = match.group(0)
            if DIRECT_POP.search(block):
                issues.append(
                    f"POP: {rel} AlertDialog+TextField block still uses direct Navigator.pop"
                )
                break

    if not defer_helper or defer_helper not in text:
        label = defer_helper or CANONICAL_DEFER
        issues.append(f"DISPOSE: {rel} missing {label} usage")

    if INLINE_CTRL_BEFORE_DIALOG.search(text):
        issues.append(
            f"INLINE: {rel} creates TextEditingController inline before showDialog"
        )

    return True, issues


def main(argv: list[str]) -> int:
    if len(sys.argv) != 2:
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

    pop_helper, defer_helper = discover_dialog_helpers(lib)

    all_issues: list[str] = []
    dialog_files = 0

    for dart in sorted(lib.rglob("*.dart")):
        has_dialog, file_issues = audit_file(project, dart, pop_helper, defer_helper)
        if has_dialog:
            dialog_files += 1
            all_issues.extend(file_issues)

    if dialog_files == 0:
        print("OK: no AlertDialog+TextField dialogs found (N/A)")
        return 0

    if not pop_helper or not defer_helper:
        missing = []
        if not pop_helper:
            missing.append(CANONICAL_POP)
        if not defer_helper:
            missing.append(CANONICAL_DEFER)
        all_issues.append(
            f"HELPERS: project missing safe dialog helper(s): {', '.join(missing)}"
        )

    if all_issues:
        print(f"FAIL: {dialog_files} file(s) with input dialogs")
        for item in all_issues:
            print(f"  - {item}")
        return 1

    label = pop_helper or CANONICAL_POP
    print(f"OK: {dialog_files} input dialog file(s) use safe helpers ({label})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
