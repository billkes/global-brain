# Pawioo · New Entry Stress 滑块与附件交互

> 2026-07-07 · 活跃包 · `output/Pawioo-Flutter/Pawioo/`

## 背景

Simulator 验收 Journal → New Entry：用户反馈 **STRESS SIGNALS** 区域点不动；后续要求美化滑块；**Notes & attachments** 仅拍照无相册、录音后无法试听。

## 修复清单

| # | 现象 | 根因 | 修复 | 文件 |
|---|------|------|------|------|
| 1 | Stress 区点击无反应 | 设计为 **左滑展开**（`bindSwipeRows` 仅 `touchstart/touchend`），表单内无 click；父级 `touch-action: pan-y` 易抢横向手势 | 去掉 swipe-to-reveal，**直接展示** 4 个 intensity 滑块 | `paaow_render.js` |
| 2 | 滑块几乎看不见、难拖动 | 原生 `input[type=range]` 在 cream 底上对比度极低；`bindEditState` 误读 `data-val` 导致数值不刷新 | 新增 `.c-paaow-intensity-*`：图标行 + 可见轨道 + 渐变 fill + 徽章；修正 `input` 事件更新 `[data-val]` / `[data-fill]` | `paaow_render.js` · `paaow_baseline.css` |
| 3 | 只有 Photo（相机）无相册 | `pick-photo` 硬编码 `source: 'camera'`；`gallery` 仅 `pick-comfort` 使用 | 拆 **Camera** / **Gallery** 两按钮；`pick-gallery` → `pickImage({ source: 'gallery' })` | `paaow_render.js` · `paaow_entry.htm`（`paaow-mark-gallery`） |
| 4 | 录音后无法收听 | `play-voice` 仅在 **详情页** `renderJournalDetail`；编辑页录完只 snack，无播放 UI | 新增 `#paaow-journal-attachments` 预览区：录完/编辑已有条目显示 **Play recording**；`playAudio` 带成功/失败 snack | `paaow_render.js` · `paaow_baseline.css` |

## 关键结论

### 表单页勿用「隐藏式 swipe 手势」

- CSV 差异化标签 **Swipe-to-reveal inline editor** 适合列表行，**不适合** New Entry 必填强度区——用户预期与 Chip 一致为直接可操作。
- 若保留 swipe，须至少补 **tap 展开** + 子元素 `touch-action: manipulation`。

### pickImage 与 playAudio 须编辑态可感知

- 与 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]] 一致：Bridge 成功 ≠ 用户可感知；编辑页需 **局部 DOM 刷新**（`refreshJournalAttachments`），勿 full dispatch。
- 相册与相机应 **并列入口**（`camera` / `gallery`），勿把 gallery 绑在仅 profile 用的 action 上。
- 录音 attach 后编辑页必须有 **Play**，详情页已有 `play-voice` 不够。

### 保存时附件字段

- `editState.photoPath/voicePath === undefined` → 保留 `existing` 路径；显式 `null` → 清除附件。

## 改动文件（工作区）

- `assets/paaow_vault/paaow_panels/paaow_render.js`
- `assets/paaow_vault/paaow_baseline.css`
- `assets/paaow_vault/paaow_entry.htm`

## 验收

- [ ] New Entry → Stress signals 四项滑块可直接拖动，数值实时变
- [ ] Camera 拍照 / Gallery 选图 → 预览缩略图 + 可 Remove
- [ ] Record → Stop → 出现 Play recording，可听到回放
- [ ] Save 后详情页 Play vocal note 仍正常
- [ ] H5 改动 Hot Restart 即可

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
