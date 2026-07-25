# Naiioo — S06 Save Reference 美化与选图交互（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 路由 `#/inspiration/:designId/save`

## 背景

S06 Save Reference 页视觉粗糙（单卡表单、Title 输入框与卡片同色不可见、Salon/Photo 区无层次）；选图后预览不显示；点击 Add Photo 无即时反馈且可重复点击。

## 问题诊断

| 项 | 根因 |
|----|------|
| Title 输入不可见 | `.c-zsnar-form-section` 与 `.c-zsnar-input` 同为 `--zsnar-surface-variant` 背景 |
| 选图后无预览 | `mediaUrl` 拼接缺 `/`：`http://127.0.0.1:PORT` + `photos/x.jpg` → 无效 URL |
| 预览仍 hidden | 仅 `img.hidden = false`，未 `removeAttribute('hidden')`；`--has-photo` 隐藏 trigger 后呈空白 |
| 点击无反馈 | `pick-photo` 直接 `bridgeCall`，无 barrier / busy 锁 |
| 取消误报 | `catch` 未区分 `USER_CANCELLED` |

## 方案

### 1. 页面美化（form_builder + media_picker kit）

- 顶部 kicker「Reference Ledger」+ 款式 hero（缩略图 + style chip + Poiret 标题）
- 三节 card：Title / Salon Tag / Photo（Optional）
- Title 用 `c-zsnar-input--inset`（surface 底 + outline 边框）
- Salon 改为 `c-zsnar-form-field` 可点行（pin 图标 + chevron + wheel 文案）
- Photo 用虚线 dropzone `c-zsnar-media-picker__trigger`

### 2. 预览链路

```javascript
function mediaUrl(rel) {
  var base = mediaBase.replace(/\/$/, '');
  var path = String(rel).replace(/^\//, '');
  return base + '/' + path;
}
```

- `updatePhotoPreview(id, relPath)`：设 src、`removeAttribute('hidden')`、加 `c-zsnar-media-picker--has-photo`
- `renderSaveRef` 从 `saveDraft.photoPath` 恢复已选图
- 回调同步 `res.mediaBaseUrl` → `mediaBase`

### 3. 选图 loading + 防重复

- 模块变量 `pickPhotoBusy`
- `setPickPhotoLoading(loading, triggerEl)`：disabled + `aria-busy` + trigger 文案 + `showBarrier`
- `handlePickPhoto(triggerEl)`：`Opening gallery…` → 选完 `Attaching photo…` → `finally` 清锁
- CSS：`c-zsnar-media-picker__trigger--loading`（icon spin）、`c-zsnar-btn--loading`

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `renderSaveRef`、`mediaUrl`、`updatePhotoPreview`、`setPickPhotoLoading`、`handlePickPhoto` |
| `assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同上（双文件同步） |
| `assets/zsnar_vault/zsnar_baseline.css` | S06 save-ref 样式、media-picker loading、preview display |

## 合规

- 禁 full `router.dispatch()` 刷新预览（brain §6 / media_picker kit）
- 使用 kit 类 `c-zsnar-barrier` / `c-zsnar-spinner`，非原生 loading
- Bridge `pickImage` 局部 DOM 更新

## 验收建议

1. S05 → Save to Ledger → S06：hero/三节表单视觉正常，Title 输入可见
2. Add Photo → 即时 barrier + 按钮 disabled → 选图后预览 4:3 显示，dropzone 隐藏
3. 快速连点 / 相册取消：不重复弹相册；取消无 error snackbar
4. New Session 页 Attach Photo 同样具备 loading 锁

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
