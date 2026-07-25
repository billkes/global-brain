# Stoioo — Session Detail 录音交互与底部 padding（2026-07-08）

> 活跃包 · S10 Session Detail · Voice clue · `#/sessions/:id`

## 现象

1. 滑到底部 Voice clue 区被 **Export + 三按钮** 固定底栏遮挡  
2. 点 **Voice clue** 录制无即时反馈；按钮文案不变；需再点才停  
3. 录完 `router.dispatch()` 整页重绘

## 根因

| 项 | 根因 |
|----|------|
| 遮挡 | `main` 同时挂 `--session-detail` 与 `keyboard-pad`；后者 `padding-bottom:80px` 覆盖前者 148px，不足双行 footer |
| 无录制态 | `recording=true` 等 `startRecord` 回调；无 Stop 文案 / 计时 / 动效（Ordiio 计时 UI 类坑） |
| 重绘 | `stopVoice` 成功直接 dispatch |

## 修复

### 底部留白

```css
.c-rvszp-page--session-detail.c-rvszp-keyboard-pad {
  padding-bottom: calc(208px + var(--safe-bottom));
}
```

### 录制 UX（Stoioo 差异化 · 非 Naiioo sheet / Braoio 80px 红圆）

| 机制 | 实现 |
|------|------|
| 即时反馈 | 点击即 `setVoiceRecordingUi(true)`；Bridge 失败 rollback |
| 状态行 | `Recording scene clue · M:SS / 1:30`，`recUiTimer` 1s 递增 |
| 动效 | 8 条 CSS 竖条 + clue `--live` rail 脉冲 |
| 按钮 | primary + **Stop recording** + `rvszp-mark-stop` |
| 保存 | `refreshVoiceMemoSlot(sid)` 局部 patch `#rvszp-voice-memo-slot` |

### 邻包坑对照（Play 已合规）

- Naiioo §14：`playAudio` Bridge ✓（Stoioo 已有）  
- ≥512B 短录：Dart `_rvAssertVoiceFileReadyZp` ✓  
- 禁 HTML5 Audio 主路径 ✓

## 改动文件

| 文件 | 要点 |
|------|------|
| `rvszp_entry.htm` | CSS padding / voice bars；`setVoiceRecordingUi` · `toggleVoice` · `stopVoice` · `refreshVoiceMemoSlot` |

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-SessionDetail美化与Checklist顺序流程-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §14 · §15
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §5

## 验收

- [ ] 滚到底 Voice clue + 录制按钮完全露出  
- [ ] 点录制 → 立即 Stop + 计时递增  
- [ ] 录完 Play memo 区即时出现，无整页闪

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
