# Naiioo — Photo 选图 Action Sheet（拍照 / 相册）（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 影响 New Session / Save Reference

## 背景

New Session 与 Save Reference 的 Photo 组件（`c-zsnar-media-picker`）点击后直接 `bridgeCall('pickImage', { source: 'gallery' })`，仅打开相册；副文案为 `From camera roll`，与「可拍照」预期不符。

## 需求

点击 Photo 虚线区 → 底部 Action Sheet 选择 **Take Photo** 或 **Choose from Library** → 再调 Bridge。

## 现状与约束

| 项 | 说明 |
|----|------|
| Bridge 已支持 | `ZsnarNovazsUnitInteractor._pickzsImage` 接受 `source: 'camera' \| 'gallery'`，Dart 无需改 |
| Kit 规范 | `data_display/media_picker.md`：触发须 `bottom_sheet` action 变体；禁 `<input type=file>` |
| 去风味 | Action sheet **禁止** sheet panel `stopPropagation`；backdrop 直点关闭 |
| 预览 | 选图后仍 `updatePhotoPreview` 局部刷新，禁 full `dispatch` |

## 实现

### 1. 拆分选图流程

- `handlePickPhoto(triggerEl)` → `openPhotoSourceSheet(onPick)` → 用户选 source → `runPickPhoto(triggerEl, source)`
- `runPickPhoto` 承载原 `handlePickPhoto` 主体，`bridgeCall('pickImage', { source })`

### 2. Action Sheet（`showPortal` + `closePortal`）

- Scrim：`c-zsnar-modal-scrim--action`
- Sheet：`c-zsnar-sheet--action`
- 选项：`data-action="photo-source-camera"` / `photo-source-gallery`
- 取消：`data-action="photo-source-dismiss"`（含 backdrop 直点，内层 sheet 点击不误关：`ev.target !== scrim` 判断）
- 打开前若已有 `#zsnar-portal` 先 `closePortal`

### 3. Loading 文案按来源

- `pickPhotoOpeningLabel(source)`：`Opening camera…` / `Opening library…`
- `setPickPhotoLoading(loading, triggerEl, source)` 同步 barrier 与 trigger 文案

### 4. 占位文案

- 未选图：`From camera roll` → `Camera or photo library`（New Session + Save Reference）

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `openPhotoSourceSheet`、`runPickPhoto`、`handlePickPhoto`、`pickPhotoOpeningLabel`、photoSub 文案 |
| `assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同上（双文件同步） |
| `assets/zsnar_vault/zsnar_baseline.css` | `.c-zsnar-modal-scrim--action`、`.c-zsnar-sheet--action`、`.c-zsnar-sheet--action__row`、`.c-zsnar-sheet--action__cancel` |

## 关联会话

- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-S06-SaveReference美化与选图-20260708]]（预览 / loading / mediaUrl）
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Ledger数据模型-NewSession与语音播放-20260708]]（New Session Photo 区）

## 验收建议

1. New Session → Photo → Action Sheet 两选项 + Cancel
2. Take Photo → 原生相机 → 预览更新 + snackbar
3. Choose from Library → 相册 → 同上
4. Cancel / 点遮罩 → 不调 Bridge、无 error snackbar
5. Save Reference 页 Add Photo 行为一致

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
