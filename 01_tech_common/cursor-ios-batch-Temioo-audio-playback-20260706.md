# Temioo audit-10 — voice memo length guard (2026-07-06)

**Check**: `audio_playback` — stop flow + play path must validate memo file size before persist/play.

**Issue**: Entry detail used bare `RecordConfig()`, temp file + `File.copy`, and no `await file.length()` on stop or before `just_audio` playback.

**Fix** (`tciz_flows_ciz_bundle.dart`):
- `RecordConfig(aacLc, numChannels: 1, sampleRate: 44100)` — start writes directly to `user_media/audio/<uuid>.m4a`
- Stop: `await file.length() < 512` → delete + `Recording failed or too short` dialog, skip model update
- Play: `await file.length()` guard before `setFilePath` + `play()`

**Script**: `audit_audio_playback.py` exit 0 after fix.

**Ref**: `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` · Paiooi session 20260704

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
