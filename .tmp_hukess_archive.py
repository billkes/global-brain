#!/usr/bin/env python3
"""One package hukess-archive helper (global-brain)."""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path("/Users/ios-dev/Desktop/projects/global-brain")
SESSIONS = ROOT / "1_项目/A-Crush/cursor-ios-batch/_sessions"
ARCHIVE = ROOT / "4_归档/会话沉淀-已完成"
MOC_ACTIVE = ROOT / "1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch.md"
MOC_ARCHIVE = ROOT / "4_归档/MOC-归档.md"
SESSIONS_README = SESSIONS / "README.md"
MOC_PROJECT = ROOT / "1_项目/MOC-项目.md"

ACTIVE_BASE = "1_项目/A-Crush/cursor-ios-batch"
ACTIVE_SESSION_PREFIX = f"{ACTIVE_BASE}/_sessions"
ARCHIVE_SESSION_PREFIX = "4_归档/会话沉淀-已完成"


def _rewrite_session_text(text: str, pkg: str) -> str:
    out = text
    out = out.replace(
        f"{ACTIVE_SESSION_PREFIX}/{pkg}/",
        f"{ARCHIVE_SESSION_PREFIX}/{pkg}/",
    )
    out = out.replace(f"_sessions/{pkg}/", f"{ARCHIVE_SESSION_PREFIX}/{pkg}/")
    out = out.replace(
        f"[[{ACTIVE_SESSION_PREFIX}/索引-{pkg}]]",
        f"[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]",
    )
    out = out.replace(
        f"[[_sessions/索引-{pkg}]]",
        f"[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]",
    )
    # Remove redundant 历史归档 pointer when present
    out = re.sub(
        r"\n- 历史归档：\[\[4_归档/会话沉淀-已完成/索引-"
        + re.escape(pkg)
        + r"\]\]\n",
        "\n",
        out,
    )
    # Normalize ## 导航 block tail
    if "## 导航" in out:
        nav_idx = out.rfind("## 导航")
        head = out[:nav_idx]
        nav = out[nav_idx:]
        if f"[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]" not in nav:
            nav = nav.replace(
                "## 导航\n\n",
                f"## 导航\n\n- 上级：[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]\n",
                1,
            )
        if "[[4_归档/MOC-归档]]" not in nav:
            nav = nav.rstrip() + "\n- 归档：[[4_归档/MOC-归档]]\n"
        out = head + nav
    return out


def _entry_line(pkg: str, stem: str) -> str:
    path = f"{ARCHIVE_SESSION_PREFIX}/{pkg}/{stem}"
    return f"- [[{path}|{stem}]]"


def _merge_archive_index(pkg: str, moved: list[Path]) -> None:
    idx = ARCHIVE / f"索引-{pkg}.md"
    existing = idx.read_text(encoding="utf-8") if idx.is_file() else ""
    old_count = len(
        re.findall(
            rf"\[\[{re.escape(ARCHIVE_SESSION_PREFIX)}/{re.escape(pkg)}/",
            existing,
        )
    )
    new_entries = []
    for p in sorted(moved, key=lambda x: x.name):
        stem = p.stem
        line = _entry_line(pkg, stem)
        if stem not in existing:
            new_entries.append(line)

    if existing:
        body = existing
        body = re.sub(
            r"\n## 活跃续篇\n[\s\S]*?(?=\n## 导航|\Z)",
            "\n",
            body,
        )
        body = re.sub(
            r">[^\n]*\[\[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-"
            + re.escape(pkg)
            + r"\]\][^\n]*\n",
            "",
            body,
        )
        insert_at = body.find("\n## 导航")
        if insert_at == -1:
            insert_at = len(body)
        merged_block = "\n".join(new_entries)
        if merged_block:
            body = body[:insert_at].rstrip() + "\n" + merged_block + "\n" + body[insert_at:]
        total = old_count + len(new_entries)
        body = re.sub(
            r">[^\n]*共 \d+ 篇[^\n]*\n",
            f"> 已完成包 {pkg}，共 {total} 篇。\n",
            body,
            count=1,
        )
        if not re.search(r">[^\n]*共 \d+ 篇", body):
            body = body.replace(
                f"# {pkg} 归档会话索引\n\n",
                f"# {pkg} 归档会话索引\n\n> 已完成包 {pkg}，共 {total} 篇。\n\n",
                1,
            )
        body = re.sub(
            r"- 活跃索引：\[\[[^\]]+\]\]\n",
            "",
            body,
        )
        nav = "## 导航\n\n- 归档：[[4_归档/MOC-归档]]\n"
        if "## 导航" in body:
            body = re.sub(r"## 导航[\s\S]*\Z", nav, body)
        else:
            body = body.rstrip() + "\n\n" + nav
        idx.write_text(body, encoding="utf-8")
        return

    # First-time archive (Paiooi)
    active_idx = SESSIONS / f"索引-{pkg}.md"
    src = active_idx.read_text(encoding="utf-8")
    total = len(moved)
    lines = [f"# {pkg} 归档会话索引", "", f"> 已完成包 {pkg}，共 {total} 篇。", ""]
    for p in sorted(moved, key=lambda x: x.name):
        lines.append(_entry_line(pkg, p.stem))
    cross = re.search(r"\[\[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/[^\]]+\|[^\]]+\]\]", src)
    if cross:
        lines.append(cross.group(0) + "（跨包）")
    lines.extend(["", "## 导航", "", "- 归档：[[4_归档/MOC-归档]]", ""])
    idx.write_text("\n".join(lines), encoding="utf-8")


def archive_package(pkg: str) -> int:
    src_dir = SESSIONS / pkg
    dst_dir = ARCHIVE / pkg
    if not src_dir.is_dir():
        raise SystemExit(f"缺少 _sessions/{pkg}/")
    dst_dir.mkdir(parents=True, exist_ok=True)

    moved: list[Path] = []
    for md in sorted(src_dir.glob("*.md")):
        dst = dst_dir / md.name
        text = _rewrite_session_text(md.read_text(encoding="utf-8"), pkg)
        dst.write_text(text, encoding="utf-8")
        md.unlink()
        moved.append(dst)

    _merge_archive_index(pkg, moved)

    active_idx = SESSIONS / f"索引-{pkg}.md"
    if active_idx.is_file():
        active_idx.unlink()
    if src_dir.is_dir() and not any(src_dir.iterdir()):
        src_dir.rmdir()

    # Re-apply nav fix on archived files (idempotent)
    for md in (ARCHIVE / pkg).glob("*.md"):
        md.write_text(_rewrite_session_text(md.read_text(encoding="utf-8"), pkg), encoding="utf-8")

    rewrite_global_refs(pkg)
    return len(moved)


def update_moc_active_remove(pkg: str) -> None:
    text = MOC_ACTIVE.read_text(encoding="utf-8")
    lines = text.splitlines()
    out: list[str] = []
    for line in lines:
        if f"索引-{pkg}" in line and "_sessions" in line:
            continue
        if pkg in line and "活跃会话" not in line and "待产包" not in line:
            # keep association line for batch edit later
            pass
        out.append(line)
    MOC_ACTIVE.write_text("\n".join(out) + "\n", encoding="utf-8")


def update_moc_archive_count(pkg: str, count: int, *, new: bool = False) -> None:
    text = MOC_ARCHIVE.read_text(encoding="utf-8")
    entry = f"- [[4_归档/会话沉淀-已完成/索引-{pkg}]] — {pkg}（{count} 篇）"
    if new:
        anchor = "- [[4_归档/会话沉淀-已完成/索引-_cross]]"
        if entry not in text:
            text = text.replace(anchor, entry + "\n" + anchor, 1)
    else:
        text = re.sub(
            rf"- \[\[4_归档/会话沉淀-已完成/索引-{re.escape(pkg)}\]\] — {re.escape(pkg)}（\d+ 篇）",
            entry,
            text,
        )
    MOC_ARCHIVE.write_text(text, encoding="utf-8")


def update_moc_active_association(pkg: str, count: int) -> None:
    text = MOC_ACTIVE.read_text(encoding="utf-8")
    if pkg == "Paiooi":
        text = re.sub(
            r"（[^）]*Paiooi[^）]*）",
            f" / Paiooi({count}篇)",
            text,
            count=1,
        )
        if "Paiooi(" not in text:
            text = text.replace(
                " / Wardio",
                f" / Paiooi({count}篇) / Wardio",
            )
    elif pkg == "Nailoo":
        text = text.replace("Nailoo(Phase1–7)", f"Nailoo({count}篇)")
    elif pkg == "Ordiio":
        text = re.sub(r"Ordiio(?!\()", f"Ordiio({count}篇)", text, count=1)
    elif pkg == "Swaioo":
        text = re.sub(r"Swaioo\(Phase1–7\)", f"Swaioo({count}篇)", text)
    MOC_ACTIVE.write_text(text, encoding="utf-8")


def update_sessions_readme_remove(pkg: str) -> None:
    text = SESSIONS_README.read_text(encoding="utf-8")
    text = re.sub(rf"\b{re.escape(pkg)}\s*·\s*", "", text)
    text = re.sub(rf"\s*·\s*{re.escape(pkg)}\b", "", text)
    text = re.sub(rf"├── {pkg}/[^\n]*\n", "", text)
    text = re.sub(
        rf"- 活跃包索引：\[\[_sessions/索引-{re.escape(pkg)}\]\][^\n]*\n",
        "",
        text,
    )
    SESSIONS_README.write_text(text, encoding="utf-8")


def rewrite_global_refs(pkg: str) -> None:
    """Update backlinks outside archive folder."""
    patterns = [
        (f"{ACTIVE_SESSION_PREFIX}/{pkg}/", f"{ARCHIVE_SESSION_PREFIX}/{pkg}/"),
        (f"[[{ACTIVE_SESSION_PREFIX}/索引-{pkg}]]", f"[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]"),
        (f"[[_sessions/索引-{pkg}]]", f"[[{ARCHIVE_SESSION_PREFIX}/索引-{pkg}]]"),
    ]
    for path in ROOT.rglob("*.md"):
        if f"/{pkg}/" not in str(path) and f"索引-{pkg}" not in path.name:
            if pkg not in path.read_text(encoding="utf-8", errors="ignore"):
                continue
        if "_sessions/_cross" in str(path):
            pass  # still update cross refs to archive index
        rel = path.relative_to(ROOT)
        if str(rel).startswith("4_归档/会话沉淀-已完成/"):
            continue
        text = path.read_text(encoding="utf-8")
        new = text
        for old, rep in patterns:
            new = new.replace(old, rep)
        if pkg == "Paiooi" and path == MOC_PROJECT:
            new = re.sub(
                rf"\| {pkg} \| 推进中 \| `_sessions/{pkg}/`[^\|]*\|",
                f"| {pkg} | 已归档 | `4_归档/会话沉淀-已完成/{pkg}/`（29 篇） |",
                new,
            )
        if new != text:
            path.write_text(new, encoding="utf-8")


def verify(pkg: str) -> None:
    import subprocess

    r1 = subprocess.run(
        [
            "rg",
            "-l",
            f"{ACTIVE_SESSION_PREFIX}/{pkg}",
            str(ROOT / "1_项目"),
            str(ROOT / "4_归档"),
        ],
        capture_output=True,
        text=True,
    )
    hits = [h for h in (r1.stdout or "").splitlines() if h.strip()]
    hits = [h for h in hits if "_cross" not in h or f"索引-{pkg}" in h]
    if hits:
        raise SystemExit(f"残留活跃引用 {pkg}: {hits[:8]}")


def main() -> None:
    pkg = sys.argv[1]
    new = pkg == "Paiooi"
    n = archive_package(pkg)
    update_moc_active_remove(pkg)
    total = _archived_total(pkg)
    update_moc_archive_count(pkg, total, new=new)
    update_moc_active_association(pkg, total)
    update_sessions_readme_remove(pkg)
    verify(pkg)
    print(f"archived {pkg}: {n} moved, total {_archived_total(pkg)}")


def _archived_total(pkg: str) -> int:
    d = ARCHIVE / pkg
    return len(list(d.glob("*.md"))) if d.is_dir() else 0


if __name__ == "__main__":
    main()
