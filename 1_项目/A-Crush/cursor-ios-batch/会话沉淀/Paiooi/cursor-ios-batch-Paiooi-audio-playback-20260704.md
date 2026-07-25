# Paiooi audit-10 — voice memo file length guard (2026-07-04)

**Check**: `audio_playback` — stop flow + play path must validate memo file size before persist/play.

**Issue**: `_PiaiiVoiceiiRecorderSheet` saved relative path on stop without `await file.length()`; reading detail played any resolved file.

**Fix**:
- `PiaiiAppFeatureFlags.piaiiVoiceiiMinBytes = 512`
- Stop: resolve file → if `< 512` delete + `Recording failed or too short` dialog, skip Redux
- Play: `await piaiiFileii.length()` guard before `AudioPlayer.play`

**Script**: `audit_audio_playback.py` exit 0 after fix.

**Ref**: `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
