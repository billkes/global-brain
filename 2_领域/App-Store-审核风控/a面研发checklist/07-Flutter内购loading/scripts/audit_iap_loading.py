#!/usr/bin/env python3
"""Audit Flutter IAP store loading patterns. Exit 1 if issues remain."""

from __future__ import annotations

import re
import sys
from pathlib import Path

IAP_IMPORT = re.compile(r"package:in_app_purchase/in_app_purchase\.dart")
PURCHASE_STREAM = re.compile(r"purchaseStream\s*\.\s*listen\s*\(")
QUERY_METHOD = re.compile(
    r"(?:Future<void>|async)\s+\w*(?:query|Query)\w*(?:Products|ProductsaO|Productsxb|ProductsFe|Ei)\s*\(",
    re.MULTILINE,
)
QUERYING_FIELD = re.compile(
    r"_querying\w*\s*=\s*true|queryingFe\s*=\s*true|queryingao\s*=\s*true|queryingxb\s*=\s*true|_deQueryingEi\s*=\s*true",
)
QUERYING_CLEAR_FINALLY = re.compile(
    r"finally\s*\{[\s\S]{0,400}?(?:_querying\w*|queryingFe|queryingao|queryingxb|_deQueryingEi)\s*=\s*false",
    re.MULTILINE,
)

HIDE_LOADER = re.compile(
    r"_hideLoader\w*\(|_hideFeLoader\(|_deHidePurchaseLoader\w*\(",
)
SHOW_LOADER = re.compile(
    r"_showLoader\w*\(|showFeLoader|_deShowPurchaseLoader\w*\(|showLoader\w*\(",
)
ON_STATE_CALLBACK = re.compile(
    r"onState(?:Changed|FeChanged)\w*\s*:\s*\(\)\s*(?:=>|\{)",
)

# Safe: dismiss loader when purchase no longer in progress (same callback block).
SAFE_STATE_DISMISS = re.compile(
    r"onState(?:Changed|FeChanged)\w*\s*:\s*\(\)\s*\{[\s\S]{0,600}?"
    r"![\s\S]{0,120}?(?:purchaseInProgress\w*|purchaseFeInProgress|deBuyingEi)"
    r"[\s\S]{0,220}?"
    r"(?:_hideLoader\w*|_hideFeLoader|markFeLoaderHidden|_deHidePurchaseLoader)",
    re.MULTILINE,
)

# Safe: Skiioy-style combined check in one if.
SAFE_SKIIOY_DISMISS = re.compile(
    r"!\s*_presenterFe\.purchaseFeInProgress\s*&&\s*_presenterFe\.loaderFeShown",
)

# Safe: Reioyy while-loop dismiss.
SAFE_REIOYY_DISMISS = re.compile(
    r"while\s*\(\s*_deIapStoreEi\.deBuyingEi\s*\)[\s\S]{0,400}_deHidePurchaseLoader",
    re.MULTILINE,
)

MAIN_DART_NAMES = {"main.dart"}


def has_iap(lib: Path) -> bool:
    for dart in lib.rglob("*.dart"):
        text = dart.read_text(errors="ignore")
        if IAP_IMPORT.search(text) or PURCHASE_STREAM.search(text):
            return True
    return False


def audit_query_finally(project: Path, dart: Path) -> list[str]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not PURCHASE_STREAM.search(text):
        return issues

    if not QUERYING_FIELD.search(text):
        return issues

    for match in QUERY_METHOD.finditer(text):
        start = match.start()
        chunk = text[start : start + 1200]
        if QUERYING_FIELD.search(chunk) and not QUERYING_CLEAR_FINALLY.search(chunk):
            line = text[:start].count("\n") + 1
            issues.append(
                f"QUERY: {rel}:{line} query method sets querying=true without finally=false"
            )

    return issues


def audit_store_loader_dismiss(project: Path, dart: Path) -> list[str]:
    rel = dart.relative_to(project)
    text = dart.read_text(errors="ignore")
    issues: list[str] = []

    if not (SHOW_LOADER.search(text) and HIDE_LOADER.search(text)):
        return issues

    if not ON_STATE_CALLBACK.search(text):
        if SAFE_REIOYY_DISMISS.search(text):
            return issues
        if PURCHASE_STREAM.search(text):
            return issues
        return issues

    if SAFE_STATE_DISMISS.search(text):
        return issues
    if SAFE_SKIIOY_DISMISS.search(text):
        return issues
    if SAFE_REIOYY_DISMISS.search(text):
        return issues

    # Bare setState-only callback is a known bug pattern.
    bare_setstate = re.compile(
        r"onState(?:Changed|FeChanged)\w*\s*:\s*\(\)\s*=>\s*setState\s*\(\s*\(\)\s*\{\s*\}\s*\)",
    )
    if bare_setstate.search(text):
        issues.append(
            f"LOADER: {rel} onStateChanged only setState; missing !purchaseInProgress hideLoader"
        )
        return issues

    if ON_STATE_CALLBACK.search(text) and HIDE_LOADER.search(text):
        issues.append(
            f"LOADER: {rel} has purchase loader but onStateChanged may not dismiss on cancel/error"
        )

    return issues


def audit_early_listen(project: Path, dart: Path) -> list[str]:
    rel = dart.relative_to(project)
    if dart.name not in MAIN_DART_NAMES and "bootstrap" not in dart.name.lower():
        if "shell" not in dart.name.lower() and "welcome" not in dart.name.lower():
            return []

    text = dart.read_text(errors="ignore")
    if not PURCHASE_STREAM.search(text):
        return []

    line = text[: PURCHASE_STREAM.search(text).start()].count("\n") + 1
    return [f"LISTEN: {rel}:{line} purchaseStream.listen in app entry (move to store init)"]


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(
            "Usage: audit_iap_loading.py <flutter_project_dir>",
            file=sys.stderr,
        )
        return 2

    project = Path(argv[1]).expanduser().resolve()
    lib = project / "lib"
    if not lib.is_dir():
        print(f"ERROR: missing lib/: {lib}", file=sys.stderr)
        return 2

    if not has_iap(lib):
        print("OK: no in_app_purchase usage found (N/A)")
        return 0

    all_issues: list[str] = []

    for dart in sorted(lib.rglob("*.dart")):
        all_issues.extend(audit_query_finally(project, dart))
        all_issues.extend(audit_store_loader_dismiss(project, dart))
        all_issues.extend(audit_early_listen(project, dart))

    if all_issues:
        print(f"FAIL: {len(all_issues)} IAP loading issue(s)")
        for item in all_issues:
            print(f"  - {item}")
        return 1

    print("OK: IAP loading patterns look safe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
