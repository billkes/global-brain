# Fanioo 倒數頁 UI 美化 — 對話沉澱（hukess-end · 2026-07-03）

## 用戶意圖

美化 **COMEBACK STAGE** 倒數頁（`RtfamCountdownRunner`）；附模擬器截圖：單調白卡 + 一行 `7D 7H 21M` + 底部六角控制鈕，層次弱、對比低。

## 交付

| 項目 | 狀態 |
|------|------|
| `rtfam_countdown_runner.dart` UI 精修 | ✅ |
| `dart analyze` 零 issue | ✅ |
| 業務邏輯不變 | ✅ |

**Repo：** `cursor-ios-batch/output/Fanioo-Flutter` · **分支：** 工作區未 commit（同 git_status 大批 Fanioo 改動）

## 實作摘要

對齊 Fanioo 視覺鎖（navy `#0B1F3A` + gold `#C9A227`、20pt slab、hex frame），復用 Coin Store / Compose 已沉澱模式：

1. **事件卡** — 左 gold slab(16pt) + `RtfamHexFrame` timer + idol/occasion + RUNNING/PAUSED/READY pill
2. **英雄倒數** — D/H/M/S 分段數字格（72×、`displayLarge` 36pt）；漸層外框；running 時 gold 邊框 2pt；歸零顯示 EVENT TIME
3. **控制列** — 漸層底板 + Play/Pause/Reset（52pt hex + 標籤）；選中 gold stroke
4. **STYLING NOTES** — 4×20 gold bar 標題 + 左 slab 卡片
5. **即時刷新** — `Timer.periodic(1s)` + dispose 取消；秒數跳動

私有組件：`_RtfamCountdownEventCard`、`_RtfamCountdownHero`、`_RtfamCountdownDigit`、`_RtfamCountdownControl`、`_RtfamCountdownSectionHeader`

## 參考 brain / 規範

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-designer-visual-lock-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-iap-compose-ui-polish-20260703.md`（section header / slab / 漸層 checklist）
- Runway 首頁倒數入口卡（`rtfam_runway_home.dart`）視覺一致

## 驗證命令

```bash
cd Fanioo && dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_countdown_runner.dart
```

## 關聯條目

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-countdown-runner-ui-20260703.md`（技術要點）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
