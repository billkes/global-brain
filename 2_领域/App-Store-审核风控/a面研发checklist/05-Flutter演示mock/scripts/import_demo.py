#!/usr/bin/env python3
"""Import or clear demo_mock bundle in an iOS Simulator app container.

Supports multiple booted simulators via interactive pick or --udid.
Deploy to <项目>/demo_mock/import_demo.py (ROOT = script directory).
"""

from __future__ import annotations

import argparse
import json
import plistlib
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "manifest.json"


@dataclass(frozen=True)
class BootedSimulator:
    udid: str
    name: str
    runtime: str


def load_manifest() -> dict:
    if not MANIFEST.is_file():
        sys.exit(f"缺少 {MANIFEST}")
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def _substitute_date_tokens(text: str) -> str:
    today = date.today()
    yesterday = today - timedelta(days=1)
    text = (
        text.replace("{{TODAY}}", today.isoformat())
        .replace("{{YESTERDAY}}", yesterday.isoformat())
    )

    def replace_days_ago(match: re.Match[str]) -> str:
        days = int(match.group(1))
        return (today - timedelta(days=days)).isoformat()

    return re.sub(r"\{\{DAYS_AGO:(\d+)\}\}", replace_days_ago, text)


def resolve_value(value: object) -> object:
    if value == "{{TODAY}}":
        return date.today().isoformat()
    if isinstance(value, str) and value.startswith("{{FILE:") and value.endswith("}}"):
        rel = value[7:-2].strip()
        path = ROOT / rel
        if not path.is_file():
            sys.exit(f"缺少 manifest 引用文件: {path}")
        raw = _substitute_date_tokens(path.read_text(encoding="utf-8")).strip()
        try:
            return json.dumps(
                json.loads(raw),
                separators=(",", ":"),
                ensure_ascii=False,
            )
        except json.JSONDecodeError:
            return raw
    return value


def terminate_app(bundle_id: str, udid: str) -> None:
    """Kill the target app so prefs/media writes are not overwritten in memory."""
    subprocess.run(
        ["xcrun", "simctl", "terminate", udid, bundle_id],
        capture_output=True,
        text=True,
        check=False,
    )


def flush_prefs_daemon() -> None:
    """Drop cfprefsd cache so the next cold start reads the on-disk plist."""
    subprocess.run(["killall", "cfprefsd"], capture_output=True, check=False)


def list_booted_simulators() -> list[BootedSimulator]:
    proc = subprocess.run(
        ["xcrun", "simctl", "list", "devices", "booted", "-j"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        sys.exit(f"无法列出模拟器: {proc.stderr.strip()}")

    payload = json.loads(proc.stdout or "{}")
    devices_by_runtime = payload.get("devices") or {}
    booted: list[BootedSimulator] = []

    for runtime, devices in devices_by_runtime.items():
        runtime_label = runtime.rsplit(".SimRuntime.", 1)[-1].replace("-", " ")
        for device in devices or []:
            if device.get("state") != "Booted":
                continue
            udid = device.get("udid")
            name = device.get("name")
            if not udid or not name:
                continue
            booted.append(BootedSimulator(udid=udid, name=name, runtime=runtime_label))

    booted.sort(key=lambda item: (item.name.lower(), item.udid))
    return booted


def print_booted_simulators(simulators: list[BootedSimulator]) -> None:
    if not simulators:
        print("当前没有 booted 模拟器。")
        return
    print("Booted 模拟器：")
    for index, sim in enumerate(simulators, start=1):
        print(f"  [{index}] {sim.name} ({sim.runtime})")
        print(f"      udid: {sim.udid}")


def pick_simulator(
    *,
    udid: str | None,
    simulators: list[BootedSimulator],
) -> BootedSimulator:
    if not simulators:
        sys.exit(
            "没有 booted 模拟器。请先启动 Simulator 并 boot 目标设备，"
            "且目标 App 已安装并至少运行过一次。"
        )

    if udid:
        for sim in simulators:
            if sim.udid == udid:
                return sim
        known = ", ".join(sim.udid for sim in simulators)
        sys.exit(f"指定 udid 未 booted 或不存在: {udid}\n当前 booted: {known}")

    if len(simulators) == 1:
        sim = simulators[0]
        print(f"使用唯一 booted 模拟器: {sim.name} ({sim.udid})")
        return sim

    print("检测到多个 booted 模拟器，请选择目标设备：")
    for index, sim in enumerate(simulators, start=1):
        print(f"  [{index}] {sim.name} ({sim.runtime})")
        print(f"      udid: {sim.udid}")

    while True:
        try:
            choice = input("输入编号 (1-{}): ".format(len(simulators))).strip()
        except EOFError:
            sys.exit(
                "非交互环境且存在多个 booted 模拟器，请使用 --udid 指定目标设备。"
            )
        if not choice.isdigit():
            print("请输入有效编号。")
            continue
        index = int(choice)
        if 1 <= index <= len(simulators):
            return simulators[index - 1]
        print("编号超出范围，请重试。")


def app_container(bundle_id: str, udid: str) -> Path:
    proc = subprocess.run(
        ["xcrun", "simctl", "get_app_container", udid, bundle_id, "data"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        sys.exit(
            "无法获取模拟器 App 容器。请确认：\n"
            "  1) 目标模拟器已 booted\n"
            "  2) 目标 App 已安装并至少运行过一次\n"
            f"  bundleId={bundle_id}\n"
            f"  udid={udid}\n"
            f"  {proc.stderr.strip()}"
        )
    return Path(proc.stdout.strip())


def prefs_path(container: Path, bundle_id: str) -> Path:
    return container / "Library" / "Preferences" / f"{bundle_id}.plist"


def prefs_key_prefix(manifest: dict) -> str:
    """Flutter shared_preferences on iOS stores keys as ``flutter.<key>``."""
    return manifest.get("preferencesKeyPrefix", "flutter.")


def storage_pref_key(logical_key: str, key_prefix: str) -> str:
    if logical_key.startswith(key_prefix):
        return logical_key
    return f"{key_prefix}{logical_key}"


def apply_preferences(
    prefs_file: Path,
    values: dict[str, object],
    *,
    key_prefix: str,
) -> None:
    prefs_file.parent.mkdir(parents=True, exist_ok=True)
    data: dict[str, object]
    if prefs_file.exists():
        with prefs_file.open("rb") as fh:
            loaded = plistlib.load(fh)
        data = loaded if isinstance(loaded, dict) else {}
    else:
        data = {}
    for logical_key, raw in values.items():
        storage_key = storage_pref_key(logical_key, key_prefix)
        data[storage_key] = resolve_value(raw)
        if logical_key != storage_key:
            data.pop(logical_key, None)
    with prefs_file.open("wb") as fh:
        plistlib.dump(data, fh)


def clear_preferences(prefs_file: Path, keys: list[str], *, key_prefix: str) -> None:
    if not prefs_file.exists():
        return
    with prefs_file.open("rb") as fh:
        loaded = plistlib.load(fh)
    if not isinstance(loaded, dict):
        return
    for logical_key in keys:
        loaded.pop(logical_key, None)
        loaded.pop(storage_pref_key(logical_key, key_prefix), None)
    with prefs_file.open("wb") as fh:
        plistlib.dump(loaded, fh)


def cmd_import(manifest: dict, bundle_id: str, udid: str) -> None:
    terminate_app(bundle_id, udid)
    container = app_container(bundle_id, udid)
    docs = container / "Documents"
    docs.mkdir(parents=True, exist_ok=True)
    print(f"容器: {container}")
    for item in manifest.get("copy", []):
        src = ROOT / item["from"]
        dest = docs / item["to"]
        if not src.is_file():
            sys.exit(f"缺少源文件: {src}\n先运行: python3 demo_mock/generate_media.py")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        print(f"  copy → Documents/{item['to']}")
    prefs = manifest.get("sharedPreferences") or {}
    if prefs:
        key_prefix = prefs_key_prefix(manifest)
        pf = prefs_path(container, bundle_id)
        apply_preferences(pf, prefs, key_prefix=key_prefix)
        flush_prefs_daemon()
        print(f"  prefs → {pf.name} ({len(prefs)} keys, prefix={key_prefix!r})")
    print(
        "导入完成。请从 Simulator 图标冷启动（勿 Hot Restart / 勿再 flutter run）。"
    )


def cmd_clear(manifest: dict, bundle_id: str, udid: str) -> None:
    terminate_app(bundle_id, udid)
    container = app_container(bundle_id, udid)
    docs = container / "Documents"
    print(f"容器: {container}")
    for rel in manifest.get("removeOnClear", []):
        target = docs / rel
        if target.is_dir():
            shutil.rmtree(target, ignore_errors=True)
            print(f"  removed dir Documents/{rel}")
        elif target.is_file():
            target.unlink(missing_ok=True)
            print(f"  removed file Documents/{rel}")
    keys = manifest.get("clearPreferences") or []
    if keys:
        key_prefix = prefs_key_prefix(manifest)
        clear_preferences(prefs_path(container, bundle_id), keys, key_prefix=key_prefix)
        flush_prefs_daemon()
        print(f"  cleared prefs ({len(keys)} keys, prefix={key_prefix!r})")
    print("清除完成。请从 Simulator 图标冷启动。")


def main() -> int:
    parser = argparse.ArgumentParser(description="demo_mock 导入 / 清除")
    parser.add_argument(
        "action",
        choices=("import", "clear", "list"),
        help="import=灌入演示数据; clear=恢复空态; list=列出 booted 模拟器",
    )
    parser.add_argument(
        "--bundle-id",
        help="覆盖 manifest.json 中的 bundleId",
    )
    parser.add_argument(
        "--udid",
        help="指定 booted 模拟器 UDID；多开时跳过交互选择",
    )
    args = parser.parse_args()

    booted = list_booted_simulators()
    if args.action == "list":
        print_booted_simulators(booted)
        return 0 if booted else 1

    manifest = load_manifest()
    bundle_id = args.bundle_id or manifest.get("bundleId")
    if not bundle_id:
        sys.exit("manifest 缺少 bundleId")

    target = pick_simulator(udid=args.udid, simulators=booted)
    print(f"目标模拟器: {target.name} ({target.udid})")

    if args.action == "import":
        cmd_import(manifest, bundle_id, target.udid)
    else:
        cmd_clear(manifest, bundle_id, target.udid)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
