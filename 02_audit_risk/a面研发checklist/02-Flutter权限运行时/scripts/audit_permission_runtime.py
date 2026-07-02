#!/usr/bin/env python3
"""Audit Flutter iOS permission_handler runtime setup.

Checks Podfile PERMISSION_* macros against Info.plist usage descriptions,
and Dart request patterns for common mistakes (isLimited, photosAddOnly).
Exit 1 if issues remain.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PUBSPEC_PLUGIN_HINTS = (
    "permission_handler",
    "image_picker",
    "gal:",
    "record:",
    "flutter_local_notifications",
)

INFO_KEYS = {
    "NSCameraUsageDescription": "PERMISSION_CAMERA=1",
    "NSMicrophoneUsageDescription": "PERMISSION_MICROPHONE=1",
    "NSPhotoLibraryUsageDescription": "PERMISSION_PHOTOS=1",
    "NSPhotoLibraryAddUsageDescription": "PERMISSION_PHOTOS=1",
}

DART_PERMISSION_IMPORT = re.compile(
    r"package:permission_handler/permission_handler\.dart"
)
DART_PHOTOS_REQUEST = re.compile(
    r"Permission\.photos\s*\.\s*request\s*\(", re.IGNORECASE
)
DART_ISLIMITED_OK = re.compile(
    r"status\.isLimited|\.isLimited", re.IGNORECASE
)
DART_PHOTOS_ADD_ONLY = re.compile(
    r"Permission\.photosAddOnly", re.IGNORECASE
)
DART_NOTIFICATION_REQUEST = re.compile(
    r"requestPermissions\s*\(", re.IGNORECASE
)


def needs_permission_check(project: Path) -> bool:
    pubspec = project / "pubspec.yaml"
    if pubspec.is_file():
        text = pubspec.read_text(encoding="utf-8", errors="ignore")
        if any(hint in text for hint in PUBSPEC_PLUGIN_HINTS):
            return True
    lib = project / "lib"
    if lib.is_dir():
        for dart in lib.rglob("*.dart"):
            text = dart.read_text(encoding="utf-8", errors="ignore")
            if DART_PERMISSION_IMPORT.search(text):
                return True
            if "Permission." in text:
                return True
    return False


def audit_plist(project: Path) -> list[str]:
    plist = project / "ios" / "Runner" / "Info.plist"
    if not plist.is_file():
        return ["INFOPLIST: ios/Runner/Info.plist not found"]
    text = plist.read_text(encoding="utf-8", errors="ignore")
    declared = {key for key in INFO_KEYS if key in text}
    return declared


def audit_podfile(project: Path, declared_plist_keys: set[str]) -> list[str]:
    podfile = project / "ios" / "Podfile"
    issues: list[str] = []
    if not podfile.is_file():
        return ["PODFILE: ios/Podfile not found"]

    text = podfile.read_text(encoding="utf-8", errors="ignore")
    macros = set()
    for key in declared_plist_keys:
        macro = INFO_KEYS[key]
        if macro in text:
            macros.add(macro)

    expected = {INFO_KEYS[k] for k in declared_plist_keys}
    missing = expected - macros
    if missing:
        issues.append(
            "PODFILE: missing PERMISSION_* macros for declared Info.plist keys: "
            + ", ".join(sorted(missing))
        )
    return issues


def audit_dart(lib: Path) -> list[str]:
    issues: list[str] = []
    has_photos_request = False
    has_photos_add_only = False
    has_limited_ok = False
    has_notification_plugin = False
    has_notification_request = False

    for dart in sorted(lib.rglob("*.dart")):
        text = dart.read_text(encoding="utf-8", errors="ignore")
        if DART_PHOTOS_REQUEST.search(text):
            has_photos_request = True
        if DART_PHOTOS_ADD_ONLY.search(text):
            has_photos_add_only = True
        if DART_ISLIMITED_OK.search(text):
            has_limited_ok = True
        if "flutter_local_notifications" in text.lower():
            has_notification_plugin = True
        if DART_NOTIFICATION_REQUEST.search(text):
            has_notification_request = True

    if has_photos_request and not has_limited_ok:
        issues.append(
            "DART: photo picker request should accept isLimited status "
            "(!status.isGranted && !status.isLimited)"
        )
    if has_photos_request and not has_photos_add_only:
        issues.append(
            "DART: save/export to photos should try Permission.photosAddOnly first"
        )
    if has_notification_plugin and not has_notification_request:
        issues.append(
            "DART: flutter_local_notifications should requestPermissions() "
            "before scheduling (when auto-request is disabled)"
        )
    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: audit_permission_runtime.py <flutter_project_dir>", file=sys.stderr)
        return 2

    project = Path(sys.argv[1]).expanduser().resolve()
    lib = project / "lib"
    if not lib.is_dir():
        print(f"ERROR: missing lib/: {lib}", file=sys.stderr)
        return 2

    if not needs_permission_check(project):
        print("OK: no permission_handler related plugins found (N/A)")
        return 0

    plist_keys = audit_plist(project)
    if isinstance(plist_keys, list) and plist_keys and "not found" in plist_keys[0]:
        print("FAIL: missing Info.plist")
        for item in plist_keys:
            print(f"  - {item}")
        return 1

    issues: list[str] = []
    if not plist_keys:
        issues.append(
            "INFOPLIST: no NS*UsageDescription keys declared for camera/microphone/photos"
        )
    issues.extend(audit_podfile(project, set(plist_keys)))
    issues.extend(audit_dart(lib))

    if not issues:
        print("OK: permission runtime setup looks safe")
        return 0

    print(f"FAIL: {len(issues)} permission runtime issue(s)")
    for item in issues:
        print(f"  - {item}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
