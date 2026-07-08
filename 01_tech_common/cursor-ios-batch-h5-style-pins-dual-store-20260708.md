# H5 壳：置顶条 `style_pins_v1` 与 `isPinned` 双写

> Naiioo audit-extra-1（2026-07-08）

## 现象

- S04 置顶条 UI 正常：`getPinnedRefs()` 按 `isPinned` 过滤、`slice(0,3)`，点击 `ref-detail` 进 S05 带 `c-zsnar-flip__inner--flipped`。
- 审计仍 FAIL：`togglePin` 只写 `saved_references_v1` 内字段，**未**写 `功能文档.md` 约定的 `style_pins_v1`（`StylePin.referenceId`）。

## 根因

功能文档把 **实体字段**（`SavedReference.isPinned`）与 **独立存储键**（`style_pins_v1`）都列在契约里；实现者常只 denormalize 到 reference 数组，漏掉专用 key。

## 修复

1. `store.stylePins` getter/setter → `localStorage['style_pins_v1']`。
2. `togglePin`：pin 时 `pins.push({ referenceId: id })` + `ref.isPinned = true`；unpin 时 splice + `false`；**先** `store.stylePins = pins`。
3. `getPinnedRefs`：以 `style_pins_v1` 为序源（`slice(0,3)` map 到 references）；可选 `syncStylePinsFromRefs()` 迁移旧数据（仅有 `isPinned`、无 pins 数组）。

## 审计要点

| 项 | 验证 |
|----|------|
| 条数 | ≤3 tiles |
| 数据源 | 仅 pinned references（经 `style_pins_v1` 解析） |
| 导航 | `data-action="ref-detail"` → `#/inspiration/:id` + flip class |
| 持久化 | `localStorage.style_pins_v1` 在 toggle 后更新 |

## 导航

- 上游：[[MOC-iOS-Flutter-开发]]
- 批次：[[MOC-cursor-ios-batch]]
