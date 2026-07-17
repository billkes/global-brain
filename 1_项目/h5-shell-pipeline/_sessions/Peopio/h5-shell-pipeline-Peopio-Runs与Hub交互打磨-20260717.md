# Peopio — Runs / Hub 交互打磨（续跑会话）

## 结论

Peopio TEST-0717 在 Harbor Trust 配色落地后的 **H5 交互续跑**：Circle 轨道 FAB、Runs 台账页、新增事件/排练弹窗、草稿删除与层级修复。

## 1. 新增事件可选配图

| 项 | 落点 |
|----|------|
| 组件 | `h5/src/components/AddEventSheet.vue` |
| 流程 | One-line plan 之后 → 可选「Add photo」→ `MediaSourceSheet` + `pickImageWithSource` |
| 存储 | `addEventForProfile(..., photoPath?)` |

无图亦可保存；有图预览/清除。

## 2. Runs 页 KPI 与 CTA

| 改动 | 说明 |
|------|------|
| KPI 条 | 8 张独立卡片 → 单块 **4×2** 分割面板，高度约减半 |
| 「New Rehearsal Plan」 | 移除列表内大按钮；新建仅 **TopBar +** |
| 筛选与新建 | `filterCourse` 映射 course；**All / Work 均默认 `work`**；Social/Family 芯片选中时新建跟类型走 |

## 3. Hub 麦克风 FAB

| 手势 | 行为 |
|------|------|
| **点按** | 自动练最 urgent（48h 内会面 + ready draft / 近 3 天 OT run）→ 否则 recent ready → 否则最近 draft |
| **长按 (~420ms)** | `OrbitRehearsePicker` 列表自选 |
| 提示 | FAB 下 `Tap · urgent/recent` + `Hold · choose` |

逻辑：`HubView.logic.ts` · 组件 `OrbitRehearsePicker.vue`。

## 4. Runs 卡片与弹窗

| 项 | 改动 |
|----|------|
| Session 缩略图角标 | 移除 `runs-card__thumb-count`（保留底部 `N slides` pill） |
| New rehearsal 弹窗层级 | 原嵌在 `.page-shell` 内 → **TopBar 盖住弹窗顶**；改为 **TopBar 同级** + `Teleport to="body"` |
| `--top` 弹窗 padding | `kit.css`：`padding-top` 改为 `--beydd-page-inset-top + 8px`（非仅 safe-top） |
| New rehearsal 分步 | Step1 选 Work/Social/Family → Step2 按 orbit lane 过滤联系人 → Start wizard |
| 草稿长按删除 | 滑动误触：移动 **>12px** 或 **scroll** 取消；时长 **560ms** |
| 删除确认 | 自定义 `DeleteDraftConfirm.vue`（禁 `window.confirm`） |

## 5. 关键文件

```
Peopio/h5/src/views/RunsView.vue
Peopio/h5/src/views/RunsView.logic.ts
Peopio/h5/src/views/HubView.vue
Peopio/h5/src/views/HubView.logic.ts
Peopio/h5/src/components/NewRehearsalSheet.vue
Peopio/h5/src/components/DeleteDraftConfirm.vue
Peopio/h5/src/components/OrbitRehearsePicker.vue
Peopio/h5/src/components/AddEventSheet.vue
Peopio/h5/src/styles/kit.css
Peopio/h5/src/styles/page-kit.css
```

## 6. 踩坑（已提纯）

- **fixed TopBar 盖住 modal**：`.page-shell` 为 stacking level 0，其内 `z-index:120` 的 veil 仍低于同级 TopBar `z-index:40` → [[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] §modal 层级
- **列表长按 + 滚动**：Timer 未监听 move/scroll → 滑 draft 网格误删 → 需 window `pointermove` + `.h5-app-shell` scroll 取消

## 7. 未验 / 待续

- Native Bridge / Info.plist 变更需 **重装 iOS 包**
- `dev.h5.build` + 真机截图回归 Runs 删除流、New rehearsal 两步流

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 关联：[[Peopio/h5-shell-pipeline-Peopio-HarborTrust配色与TabBar-20260717]] · [[Peopio/h5-shell-pipeline-Peopio-Tab1关系星域-20260717]] · [[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
