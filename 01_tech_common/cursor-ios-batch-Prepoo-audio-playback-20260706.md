# Prepoo audit-10 — voice memo length guard (2026-07-06)

**Check**: `audio_playback` — stop + play must validate memo file size.

**Issue**: `erbpv_journal_erp_views_bv.dart` used bare `RecordConfig()`, temp path + `_erbpvCopyToMediaDirbv` after stop, no `await file.length()`; `AudioPlayer` wired but no playback UI.

**Fix**:
- `_erbpvVoiceConfigbv`: `aacLc` + `numChannels: 1` + `sampleRate: 44100`; start writes directly to final relative path
- Stop: `await file.length() < 512` → delete + `Recording failed or too short`
- Play: same length guard before `setFilePath` + `play()`; voice note row with play/pause/delete

**Script**: `audit_audio_playback.py` exit 0 after fix.

**Ref**: Temioo/Mockoo sessions · checklist `08-Flutter录音回放/SKILL.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
