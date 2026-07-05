#!/usr/bin/env python3
"""Audit Flutter legal URLs vs product doc. Exit 1 if placeholders remain."""

from __future__ import annotations

import re
import sys
from pathlib import Path

PLACEHOLDER_MD = re.compile(
    r"\[Link Placeholder\]|\[App Name\]|此处预留协议链接",
    re.I,
)
LEGAL_URL_FILE = re.compile(r"legal.*url", re.I)
HTTPS_URL = re.compile(r"https?://[^\s'\"`]+")
TEMPLATE_HOST = re.compile(
    r"https?://[a-z0-9-]+\.app/(privacy|terms|privacy-policy|terms-of-service)",
    re.I,
)
LOCAL_LEGAL_ASSET = re.compile(r"assets/legal/")
LEGAL_WEB_FILE = re.compile(r"legal", re.I)


def find_product_doc(project: Path) -> Path | None:
    for p in project.glob("*.md"):
        if " - " in p.name and " & " in p.name:
            return p
    return None


def find_legal_url_files(project: Path) -> list[Path]:
    lib = project / "lib"
    if not lib.is_dir():
        return []
    out: list[Path] = []
    for p in lib.rglob("*.dart"):
        if LEGAL_URL_FILE.search(p.name) or LEGAL_URL_FILE.search(str(p)):
            out.append(p)
    return sorted(out)


def extract_https(text: str) -> list[str]:
    return HTTPS_URL.findall(text)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: audit_legal_urls.py <flutter_project_dir>", file=sys.stderr)
        return 2

    project = Path(argv[1]).expanduser().resolve()
    issues: list[str] = []

    legal_dir = project / "assets" / "legal"
    if legal_dir.is_dir():
        files = sorted(legal_dir.rglob("*"))
        issues.append(
            f"ASSETS: directory exists assets/legal/ ({len(files)} file(s))"
        )

    pubspec = project / "pubspec.yaml"
    if pubspec.is_file():
        pub_text = pubspec.read_text(errors="ignore")
        if LOCAL_LEGAL_ASSET.search(pub_text):
            issues.append("PUBSPEC: still declares assets/legal/")

    product = find_product_doc(project)
    if product is None:
        issues.append("PRODUCT_DOC: missing `{主名字} - *.md`")
    else:
        text = product.read_text(errors="ignore")
        if PLACEHOLDER_MD.search(text):
            issues.append(f"PRODUCT_DOC: placeholder in {product.name}")
        urls = extract_https(text)
        if len(urls) < 2:
            issues.append(
                f"PRODUCT_DOC: need 2 HTTPS URLs in {product.name} (found {len(urls)})"
            )
        for u in urls:
            if TEMPLATE_HOST.search(u):
                issues.append(f"PRODUCT_DOC: template URL {u}")

    legal_files = find_legal_url_files(project)
    dart_urls: list[str] = []
    for f in legal_files:
        text = f.read_text(errors="ignore")
        for u in extract_https(text):
            dart_urls.append(u)
            if TEMPLATE_HOST.search(u):
                issues.append(f"DART: template URL in {f.relative_to(project)} -> {u}")

    if not legal_files:
        issues.append("DART: no `*legal*url*` constants file under lib/")

    lib = project / "lib"
    if lib.is_dir():
        for p in lib.rglob("*.dart"):
            text = p.read_text(errors="ignore")
            if LOCAL_LEGAL_ASSET.search(text):
                issues.append(
                    f"DART: assets/legal referenced in {p.relative_to(project)}"
                )
            if LEGAL_WEB_FILE.search(p.name) and "loadHtmlString" in text:
                issues.append(
                    f"DART: loadHtmlString in legal WebView {p.relative_to(project)}"
                )

    unique_dart = sorted(set(dart_urls))
    if len(unique_dart) < 2:
        issues.append(
            f"DART: need privacy + user HTTPS URLs in constants (found {len(unique_dart)})"
        )

    print(f"project: {project.name}")
    print(f"product_doc: {product.name if product else '—'}")
    print(f"legal_url_files: {len(legal_files)}")
    print(f"dart_urls: {len(unique_dart)}")

    if issues:
        print(f"\nISSUES ({len(issues)}):")
        for item in issues:
            print(f"  {item}")
        return 1

    print("OK: legal URLs configured")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
