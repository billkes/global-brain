# h5_shell 语音 60s 上限 — 壳 push + H5 toast（2026-07-07）

**Check**: audit-extra-9 · Bridge B03 · Pawioo

## 坑

1. H5 `record-voice` 若 `startRecord` 后立即 `setTimeout(..., 100)` 调 `stopRecord`，等于假录音，壳侧 60s Timer 永远测不到。
2. 壳 60s 自动 `_stopaoStopRecord` 若只回 `startRecord` 的 `callbackId`，H5 已在 `recordStarted` 消费回调，**收不到 path / limit 信号**。

## 模式

| 层 | 做法 |
|----|------|
| 壳 | `recordaoMaxSec=60` + `Timer` → `_recordaoLimitHit=true` → `stopRecord` 成功时除 callback 外再 `_emitaoPush('recordStopped&path=…&limitReached=1')`（无 callbackId） |
| H5 | 按钮 toggle：`startRecord` ↔ `stopRecord`；`onEvent` 监听无 callbackId 的 `recordStopped+limitReached=1` → snack **「60 second limit reached」**（对齐视觉蓝图） |

## 导航

- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 壳 Bridge：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-pawioo-shell-bridge-20260707]]
