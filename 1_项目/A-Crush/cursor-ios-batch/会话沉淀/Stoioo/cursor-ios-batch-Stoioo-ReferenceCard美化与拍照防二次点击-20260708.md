# Stoioo：Reference Card 美化 · 拍照/相册 · 防二次点击（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · `#/sessions/:id/reference` · `data_display/media_picker`

## 1. 页面美化（方案 A）

### 现象

Reference Card 仅 `c-rvszp-media-tile` 虚线框 + 单一 gallery 按钮，中间留白，无 session 上下文。

### 修复

**`renderReference()` + CSS `panel-card--reference`**

| 区块 | 内容 |
|------|------|
| Intro | `adapt-intro`：Scene reference · lead · session · 剧本名 |
| 空态 | upload 区（相机 icon + hint）+ 双 CTA（见 §2） |
| 有图 | preview 框 + Replace / Remove |
| Footer hint | Photos stay on device · camera or library |

---

## 2. 拍照 + 相册（参考 Naiioo · 差异化实现）

### 参考与禁抄

- **参考**：Naiioo `pickPhotoBusy` + `openPhotoSourceSheet` + `runPickPhoto` + `showBarrier`
- **差异化**：Stoioo 用 `c-rvszp-ref-upload` / `c-rvszp-ref-source-sheet`（overlay-sheet），文案 Scene snap / From library；**禁** `c-zsnar-media-picker`

### 入口

| 状态 | UI | Bridge |
|------|-----|--------|
| 空态 | `pick-ref-run` 双按钮：Scene snap / Library | `pickImage({ source:'camera'\|'gallery' })` |
| 有图 Replace | `pick-ref-open` → overlay sheet 选来源 | 同上 |

Native **无需改**：`rv_bridge_rv_glyph_zp.dart` 已支持 camera/gallery 权限与 `ImageSource`。

### 防二次点击

- `refPickBusy` 布尔锁
- `setRefPickBusy(on, label)`：`disabled` + `aria-busy` + `showBarrier`
- `.finally()` 清锁
- 用户取消：Bridge `E101` 静默（Stoioo 非 Naiioo `USER_CANCELLED`）
- `remove-ref` busy 期间禁用

---

## 组件规范落盘

- `data/static/component_kit/data_display/media_picker.md` §Stoioo Reference Card + busy 模式

## 反模式

- 仅 gallery 单路径 `pick-ref` → gallery
- 无 busy 锁连点 `pickImage`
- 照抄 Naiioo `media-picker` DOM

## 验收

- 空态：Scene snap 开相机 · Library 开相册
- Replace：sheet 两来源 + Cancel
- 连点无二次 Bridge；取消无 error toast

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-NewGameNight表单美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-SessionDetail美化与Checklist顺序流程-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
