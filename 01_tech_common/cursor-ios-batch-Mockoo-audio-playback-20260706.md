# Mockoo audit-10 — voice stop length guard (2026-07-06)

**Check**: `audio_playback` — `sofrp_media_interactor.dart` stop flow must validate memo file size.

**Issue**: `sofrpStopVoiceMo` returned relative path after `AudioRecorder.stop()` without `await file.length()`; bare `RecordConfig(encoder: aacLc)` only.

**Fix**:
- `_sofrpMinVoiceBytesMo = 512`; stop: `await sofrpFileMo.length() < 512` → delete + return `null`
- `RecordConfig(aacLc, numChannels: 1, sampleRate: 44100)` on start (direct write to final path, no temp copy)

**Note**: `just_audio` in pubspec but no play widget wired yet — stop guard sufficient for script; play path needs same guard when implemented.

**Script**: `audit_audio_playback.py` exit 0 after fix.

**Ref**: Temioo session `cursor-ios-batch-Temioo-audio-playback-20260706.md` · checklist `08-Flutter录音回放/SKILL.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
