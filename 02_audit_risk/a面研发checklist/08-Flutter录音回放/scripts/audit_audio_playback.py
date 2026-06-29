#!/usr/bin/env python3
"""Audit Flutter voice memo record/playback patterns. Exit 1 if issues remain."""

from __future__ import annotations

import re
import sys
from pathlib import Path

RECORD_HINT = re.compile(
    r"AudioRecorder|package:record/|Permission\.microphone|\.m4a|trToggleVoice|voice_",
    re.IGNORECASE,
)
VIDEO_PLAYER = re.compile(r"VideoPlayerController|package:video_player/")
AUDIO_PATH_ASSIGN = re.compile(
    r"(trAudioPath|audioPath|voicePath|trVoicePath)\s*[:\)]",
    re.IGNORECASE,
)
PLAYER_WIDGET = re.compile(
    r"VoiceMemo|VoicePlayer|voice_memo_player|AudioPlayer\s*\(|TrVoiceMemo",
    re.IGNORECASE,
)
COMPOSE_NAME = re.compile(r"compose|edit|form|create|new_", re.IGNORECASE)
TEMP_VOICE_COPY = re.compile(r"temp_voice", re.IGNORECASE)
BARE_RECORD_CONFIG = re.compile(r"start\s*\(\s*const\s+RecordConfig\s*\(\s*\)")
SET_SOURCE_DEVICE_ONLY = re.compile(
    r"setSourceDeviceFile\s*\(",
    re.IGNORECASE,
)
VOICE_SIZE_CHECK = re.compile(
    r"lengthSync\s*\(\s*\)|\.length\(\)\s*[<>=!]|await\s+\w+\.length\(\)|"
    r"MinVoice|_trMinVoice|minVoiceBytes",
    re.IGNORECASE,
)
VOICE_TOGGLE = re.compile(r"trToggleVoice|toggleVoice|stop\(\)", re.IGNORECASE)


def read_text(path: Path) -> str:
    return path.read_text(errors="ignore")


def has_record_capability(project: Path, lib: Path) -> bool:
    pubspec = project / "pubspec.yaml"
    if pubspec.is_file() and re.search(r"^\s*record\s*:", read_text(pubspec), re.M):
        return True
    for dart in lib.rglob("*.dart"):
        if RECORD_HINT.search(read_text(dart)):
            return True
    return False


def audit_video_player_for_audio(lib: Path) -> list[str]:
    issues: list[str] = []
    for dart in sorted(lib.rglob("*.dart")):
        text = read_text(dart)
        if not VIDEO_PLAYER.search(text):
            continue
        if RECORD_HINT.search(text) or re.search(
            r"voice|memo|audio|mic", dart.stem, re.IGNORECASE
        ):
            rel = dart.relative_to(lib.parent)
            if "VideoPlayerController" in text:
                issues.append(
                    f"VIDEO: {rel} uses VideoPlayerController for audio-like content"
                )
    return issues


def audit_pubspec_deps(project: Path, lib: Path) -> list[str]:
    pubspec = project / "pubspec.yaml"
    if not pubspec.is_file():
        return []
    text = read_text(pubspec)
    has_record = bool(re.search(r"^\s*record\s*:", text, re.M))
    has_audio_player = bool(
        re.search(r"^\s*audioplayers\s*:", text, re.M)
        or re.search(r"^\s*just_audio\s*:", text, re.M)
    )
    playback_in_lib = any(
        PLAYER_WIDGET.search(read_text(d)) or VIDEO_PLAYER.search(read_text(d))
        for d in lib.rglob("*.dart")
    )
    if has_record and playback_in_lib and not has_audio_player:
        return ["DEPS: pubspec has record but missing audioplayers/just_audio"]
    return []


def audit_compose_player_ui(lib: Path) -> list[str]:
    issues: list[str] = []
    for dart in sorted(lib.rglob("*.dart")):
        if not COMPOSE_NAME.search(dart.name):
            continue
        text = read_text(dart)
        if not AUDIO_PATH_ASSIGN.search(text):
            continue
        if not RECORD_HINT.search(text):
            continue
        if not PLAYER_WIDGET.search(text):
            rel = dart.relative_to(lib.parent)
            issues.append(
                f"UI: {rel} stores audio path but shows no voice player widget"
            )
    return issues


def audit_record_antipatterns(lib: Path) -> list[str]:
    issues: list[str] = []
    for dart in sorted(lib.rglob("*.dart")):
        text = read_text(dart)
        if not RECORD_HINT.search(text):
            continue
        rel = dart.relative_to(lib.parent)
        if TEMP_VOICE_COPY.search(text):
            issues.append(
                f"RECORD: {rel} uses temp_voice recording path (write to final path instead)"
            )
        if BARE_RECORD_CONFIG.search(text):
            issues.append(
                f"RECORD: {rel} uses bare RecordConfig() in start() (prefer aacLc + numChannels: 1)"
            )
        if VOICE_TOGGLE.search(text) and "AudioRecorder" in text:
            if not VOICE_SIZE_CHECK.search(text):
                issues.append(
                    f"RECORD: {rel} voice stop flow missing file size validation"
                )
        if SET_SOURCE_DEVICE_ONLY.search(text) and "mimeType" not in text:
            issues.append(
                f"PLAY: {rel} uses setSourceDeviceFile without mimeType"
            )
    return issues


def main(argv: list[str]) -> int:
    if len(sys.argv) != 2:
        print(
            "Usage: audit_audio_playback.py <flutter_project_dir>",
            file=sys.stderr,
        )
        return 2

    project = Path(argv[1]).expanduser().resolve()
    lib = project / "lib"
    if not lib.is_dir():
        print(f"ERROR: missing lib/: {lib}", file=sys.stderr)
        return 2

    if not has_record_capability(project, lib):
        print("OK: no record capability — N/A")
        return 0

    issues: list[str] = []
    issues.extend(audit_video_player_for_audio(lib))
    issues.extend(audit_pubspec_deps(project, lib))
    issues.extend(audit_compose_player_ui(lib))
    issues.extend(audit_record_antipatterns(lib))

    if not issues:
        print("OK: audio playback checks passed")
        return 0

    print(f"FOUND {len(issues)} issue(s):")
    for item in issues:
        print(f"  - {item}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
