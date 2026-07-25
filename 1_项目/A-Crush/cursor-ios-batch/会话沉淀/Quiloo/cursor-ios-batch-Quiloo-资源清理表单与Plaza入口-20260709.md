# Quiloo · 资源清理 · New Sheet 保存修复 · Plaza 入口（20260709）

## 背景

Quiloo 已归档（已从 task.csv 移除）；产出 `output/Quiloo-Swift/Quiloo/`。本会话承接 H5 美化与 P1–P5 动效后的收尾与真机验收问题。

## 交付摘要

| 项 | 结论 |
|----|------|
| 未使用位图清理 | 删 `pyquy_panel_retry_offline.png`、`pyquy_frame_week_ink.png`；同步 pbxproj / 视觉锁 / 资源计划 |
| New Sheet 无法 Save | 第 3 步 Photo pane 无 `#pyquy-dur`，Save 读 DOM 得 0 → 误报；改读 `store.compose` |
| Plaza 真机难进 | Colophon 增 **Ink bridge tools** 行；版本号区 2s 长按 + 5 连点 + 扩大触控区 |

## 1. 移除未使用图片

**判定**：Retry / Export 均为纯 CSS，H5 与 Swift 运行时未引用下列 PNG。

**已删**：
- `Quiloo/ResourceLane/pyquy_panel_retry_offline.png`
- `Quiloo/ResourceLane/pyquy_frame_week_ink.png`
- `assets/img_py_lane_vb/` 下同名副本

**仍保留**：`AppIcon`、`launch_placeholder`（xcassets + `assets/pyquy_launch/`）、`demo_mock/media/sheets/mock_pyquy_*.png`

**同步**：`project.pbxproj`、`PyquyAssetScheme.swift`、`image_prompts.json`、`本包资源布局.json`、`本包视觉锁.json`、`视觉蓝图.md`、`资源计划.md`

**验收**：`xcodebuild -scheme Quiloo -destination 'generic/platform=iOS Simulator' build` → **BUILD SUCCEEDED**

## 2. New Sheet Save 失败

### 现象

第 3 步已显示 `Ready to save · Kaishu · 20 min · sample attached`，点 Save 仍 toast **Select style and duration**。

### 根因

Wizard 只渲染当前 `activePane`（step 2 时 DOM 无 `#pyquy-dur` / `#pyquy-note`）。`save-drill` 仅从 DOM 读 duration → `parseInt(undefined)` = 0。Ledger / Ready 文案读 `store.compose`，故 UI 与校验不一致。

### 修复

`save-drill` 与 `wizard-next` 对齐：DOM 优先，回退 `store.compose.durationMin` / `store.compose.note`，写回 store 再落库。

```javascript
var dur=parseInt((durEl&&durEl.value)||store.compose.durationMin||'0',10);
var note=(noteEl&&noteEl.value)||store.compose.note||'';
```

**文件**：`h5_site/pyquy_entry.htm`

## 3. Plaza 入口调整（真机验 Bridge）

### 现象

原 Settings **长按版本号 3s** 在真机易因滚动、抬手、触控区过小失败。

### 修复

| 入口 | 说明 |
|------|------|
| **Ink bridge tools** | Colophon 列表新增 `data-nav="#/plaza"` 行（非 Tab / 非主导航，合规） |
| **版本号区** | `<button class="c-pyquy-versionGate">` 扩大触控；`bindPlazaUnlock`：2s `setTimeout` 长按（Hathoo 模式）+ 5 连点（2.4s 窗） |

**路径**：任意页设置图标 → Colophon → **Ink bridge tools**

**文件**：`h5_site/pyquy_entry.htm`（`renderSettings` / `bindPlazaUnlock` / CSS）

## 前序会话（同线程摘要，已落其他笔记或本地未 commit）

- 全局 ambient + glass 背景；Launch 与 H5 splash 统一
- Stroke Desk 柱形图；章节 patch 防闪屏；Script Ladder 圆环 `x/x` + Current 区

## 待办

- 用户未要求 **git commit**
- 发版前 `PyquyShellConfig.entryURL` → prod
- 自检清单仍写「长按 3s」— 可改为「Colophon → Ink bridge tools 或版本号 2s/5×」

## 关联文件

```
output/Quiloo-Swift/Quiloo/h5_site/pyquy_entry.htm
output/Quiloo-Swift/Quiloo/Quiloo.xcodeproj/project.pbxproj
output/Quiloo-Swift/Quiloo/本包视觉锁.json
output/Quiloo-Swift/Quiloo/资源计划.md
```

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-h5场景特效-P1P5-20260709]]
