# Teavoo audit-10 — voice memo length guard (2026-07-06)

**Check**: `audio_playback` — stop flow must validate memo file size; no unchecked play.

**Issue**: `_FttezVoicePanel` in `fttez_voyage_flows.dart` used bare `RecordConfig()` and stopped without `await file.length()` — risks 28 B empty `.m4a` on simulator/edge devices.

**Fix**:
- `_fttezVoiceConfig`: `aacLc` + `numChannels: 1` + `sampleRate: 44100`
- Start writes directly to `user_media/audio/<uuid>.m4a` (relative path tracked)
- Stop: `await file.length() < 512` → delete + `Recording failed or too short` dialog
- No playback UI yet → N/A for play guard; `just_audio` already in pubspec for future detail playback

**Script**: `audit_audio_playback.py` exit 0 after fix.

**Ref**: Prepoo/Temioo/Mockoo sessions · checklist `08-Flutter录音回放/SKILL.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
