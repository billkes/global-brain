# Prepoo audit-extra-5 — voice attach pulse indicator (2026-07-07)

**Check**: Journal Entry Detail voice attach — 120s cap, **red pulse** + mm:ss while recording, delete AlertDialog confirm.

**Gap**: `erbpv_journal_erp_views_bv.dart` 录音行用静态红色 `FaIcon(microphone)` + `labelMedium`「Recording mm:ss」— 满足计时与 120s 停录，但 audit-extra-5 / 视觉锁 `recordingPulseMs: 800` 要求**动画脉冲**（Apple 录音可见指示）。

**Fix**:
- 新增 `ErbpvRecorderpPulsebv`（`erbpv_whitelist_erp_kit_bv.dart`）：`AnimationController(800ms)..repeat(reverse: true)` + danger 色 scale/opacity tween
- 录音 UI 改为 120pt `surfaceVariant` 面板 + pulse dot + `bodyLarge` + `FontFeature.tabularFigures()` mm:ss

**已满足（无需改）**: mono AAC 直写 `user_media/audio/`、≥512B 停录校验、120s `>=120` 自动 `_erbpvToggleVoiceRecordbv`、`Delete voice note?` AlertDialog、单 `AudioPlayer` play/pause。

**Ref**: Temioo `cursor-ios-batch-Temioo-voice-pulse-audit-20260706.md` · Prepoo `audit-10` audio length guard

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
