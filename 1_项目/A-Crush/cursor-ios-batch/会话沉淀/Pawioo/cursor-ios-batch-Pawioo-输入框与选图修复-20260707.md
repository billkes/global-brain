# Pawioo · New pet 输入框无法输入 + 选图无反应

> 2026-07-07 · 活跃包 · `output/Pawioo-Flutter/Pawioo/`

## 背景

Simulator 验收 New pet 表单：Name 输入框点击后仅有聚焦蓝框、键盘无法正常输入；Add comfort photo 从相册选图后页面无任何变化。

## 修复清单

| # | 现象 | 根因 | 修复 | 文件 |
|---|------|------|------|------|
| 1 | 输入框只能聚焦、无法键入 | `PaaowWebViewDeflavor` swizzle 内 `configuration.preferences.isTextInteractionEnabled = false` 关闭 WK 全部文本交互（含 input/textarea） | **移除**该设置；去风味仍靠 H5 baseline CSS + entry 守卫 + 禁 double-tap 手势 + `enableZoom(false)` | `PaaowFlutterViewController.swift` |
| 2 | 选图后无反应 | `pick-comfort` Bridge 回调仅写 `editState.comfortPhotoPath`，未更新 DOM 预览、无 snack | 新增 `refreshComfortPhotoPreview()`；`renderPetForm` 读 `editState`；新建宠用稳定 `petDraftId` | `paaow_render.js` |

## 关键结论

### isTextInteractionEnabled 与输入框互斥

- `isTextInteractionEnabled = false` 可抑制双击放大镜，但 **同时阻断** H5 input/textarea 键盘输入（聚焦环仍在）。
- 与 [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]] 早期「必须设 false」结论 **冲突**；以本修复为准：**禁止全局 false**，放大镜靠 H5 + 禁 double-tap 手势层叠。
- 同日前序会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5去风味与交互修复-20260707]] 曾去掉该设置；[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-双击放大镜native补齐-20260707]] 又加回 → 回归输入不可用。

### pickImage 回调须刷新 UI

- Bridge 落盘 + `imageSelected` 回调成功 ≠ 用户可感知；H5 **必须**更新 `<img src>`（`bridge.mediaUrl(path)`）并 snack。
- 若 `mediaPort` 尚未就绪，可 `getDeviceInfo` 重试后再设 src（最多 5 次）。
- 勿用 full `router.dispatch()` 刷新表单——会清空已填字段；优先 DOM 局部更新。

## 验收

- [ ] New pet → Name 聚焦可弹出键盘并输入
- [ ] Add comfort photo → 相册选图后 hero 区显示预览 + 「Comfort photo added」
- [ ] Save profile 后 Household 列表头像可见
- [ ] iOS 改动需 **rebuild**；H5 改动 Hot Restart 即可

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
