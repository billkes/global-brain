#!/usr/bin/env python3
"""Report MD5 duplicates among image_prompts.json live entries. Exit 1 if any."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path


def md5_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    return hashlib.md5(path.read_bytes()).hexdigest()


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: audit_placeholders.py <flutter_project_dir>", file=sys.stderr)
        return 2

    project = Path(argv[1]).expanduser().resolve()
    manifest = project / "image_prompts.json"
    if not manifest.is_file():
        print(f"missing {manifest}", file=sys.stderr)
        return 1

    data = json.loads(manifest.read_text(encoding="utf-8"))
    entries = [e for e in data.get("entries", []) if not e.get("skipped")]

    missing: list[str] = []
    by_hash: dict[str, list[tuple[str, int]]] = defaultdict(list)

    for entry in entries:
        rel = entry["path"]
        full = project / rel
        if not full.is_file():
            missing.append(rel)
            continue
        h = md5_file(full)
        if h:
            by_hash[h].append((rel, full.stat().st_size))

    dup_groups = {h: v for h, v in by_hash.items() if len(v) > 1}

    print(f"project: {project.name}")
    print(f"live_entries={len(entries)} on_disk={len(entries) - len(missing)}")

    if missing:
        print(f"\nMISSING ({len(missing)}):")
        for p in missing:
            print(f"  {p}")

    if dup_groups:
        print(f"\nDUPLICATE_MD5 ({sum(len(v) for v in dup_groups.values())} files, {len(dup_groups)} groups):")
        for h, group in sorted(dup_groups.items(), key=lambda x: -len(x[1])):
            print(f"  hash {h[:12]}... ({group[0][1]} bytes):")
            for rel, size in group:
                print(f"    {rel} ({size} B)")

    if missing or dup_groups:
        print("\nHint: treat MISSING + DUPLICATE_MD5 entries as PLACEHOLDER/replace queue for Agent GenerateImage.")
        return 1

    print("OK: no missing live entries, no duplicate MD5 among them")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
