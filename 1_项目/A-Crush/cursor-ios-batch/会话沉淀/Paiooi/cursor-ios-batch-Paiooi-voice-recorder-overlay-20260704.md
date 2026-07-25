# Paiooi audit-extra-3 — Voice Reading Memo Recorder Overlay (2026-07-04)

**Check**: Voice overlay — 120s cap, pulse + MM:SS while recording, play/pause single source, delete confirms; play path ≥512B (audit-10).

**Gap**: `_PiaiiVoiceiiRecorderSheet` had timer + immediate save on stop only — no pulse, no preview play/pause, no delete confirm; detail page lacked memo delete confirm.

**Fix**:
- Stop → validate size → **preview** (not auto-save); 120s auto-stop enters preview + SnackBar
- `AnimationController` pulse dot + tabular MM:SS while recording
- Single `AudioPlayer` for overlay preview; `DeviceFileSource(..., mimeType: 'audio/mp4')` + length guard
- `piaiiShowiiDeleteMemoConfirm` on overlay + reading detail; reducer treats `piaiiVoiceiiPath: ''` as clear
- `RecordConfig` explicit mono AAC 44100

**Ref**: `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` · Skinoo voice timer inbox note

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
