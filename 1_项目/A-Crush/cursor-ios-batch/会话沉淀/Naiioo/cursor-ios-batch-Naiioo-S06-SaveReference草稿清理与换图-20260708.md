# Naiioo — S06 Save Reference 草稿清理与换图（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 路由 `#/inspiration/:designId/save`

## 背景

Simulator 验收 S06 Save Reference：点击 **Save to Ledger** 成功后再次进入，salon tag / photo 等草稿残留；选图后 **Add Photo** 入口被 CSS 隐藏，无法更换图片。

## 问题诊断

| 项 | 根因 |
|----|------|
| 保存后残留 salon / photo | `saveDraft` 模块变量在 `submitSaveRef` 成功后未重置；进入 Save 页（`save-ref`）也未初始化 |
| 图片无法更换 | `.c-zsnar-media-picker--has-photo .c-zsnar-media-picker__trigger { display: none }` 隐藏唯一 `data-action="pick-photo"` 入口；预览 `<img>` 不可点 |
| 选图后文案回退（附带修复） | `setPickPhotoLoading` 的 `_zsnarDefaultLabel` 在首次 loading 时缓存为「Add Photo」，`finally` 恢复覆盖 `updatePhotoPreview` 写入的「Change Photo」 |

对比：`submitCreateSession` 成功后已有 `sessionDraft = { … }` 重置；`saveDraft` 缺对称逻辑。

## 方案

### 1. 草稿生命周期

```javascript
function resetSaveDraft() {
  saveDraft = { salon: '', photoPath: '' };
}
```

- **`save-ref` 导航前**：`resetSaveDraft()` → 每次打开 Save 页为干净表单
- **`submitSaveRef` 持久化后**：`resetSaveDraft()` → 与 `sessionDraft` 对称

### 2. 图片可更换（media_picker kit）

- **CSS**：去掉 has-photo 时 `display: none`；改为紧凑行内 trigger（`min-height: 48px`、实线边框）
- **HTML**：有图时预览加 `data-action="pick-photo"`；按钮文案 **Change Photo / Tap to replace**
- **`updatePhotoPreview`**：设 `data-action`、同步 trigger 文案，并更新 `_zsnarDefaultLabel` 防 loading 回退
- **`handlePickPhoto`**：点击预览时用 sibling trigger 承载 loading 态

### 3. 禁止 full dispatch

仍遵守 brain §6 / media_picker kit：预览局部 DOM 更新，不用 `router.dispatch()` 清表单。

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `resetSaveDraft`、`renderSaveRef`、`updatePhotoPreview`、`handlePickPhoto`、`save-ref` / `submitSaveRef` |
| `assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同上（双文件同步） |
| `assets/zsnar_vault/zsnar_baseline.css` | has-photo trigger 紧凑样式；预览可点 `:active` |

## 验收建议

1. S05 → Save to Ledger → 填 salon + 选图 → Save → 再进 S06：无残留 salon / photo
2. 选图后：预览可点重选；底部 **Change Photo** 可见且可换图
3. 换图 loading 结束后文案仍为 Change Photo，不回退 Add Photo
4. 相册取消：无 error snackbar；可再次点击换图

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-S06-SaveReference美化与选图-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707#§13 表单草稿 saveDraft 须对称重置]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
