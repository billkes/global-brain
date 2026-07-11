# Mockoo H5 交互修复与浅色主题迭代

> 2026-07-10 · h5_swift_shell · Mockoo-Swift/Mockoo/h5 · 活跃批次 task.csv

## 背景

单次 Cursor 会话内连续修复 Mockoo H5 壳层体验：People 头像、Atlas Pin、Ribbon 日志/设置、全局浅色主题与背景/卡片质感。

## 变更摘要

| 主题 | 文件 | 结论 |
|------|------|------|
| 收件人头像 | `PersonAvatarPicker.vue` · `NewPersonView.vue` · `PersonProfileView.vue` · `giftMedia.ts` | 补 Choose/Take/Remove UI；`resolveGiftImageUrl` 走 `mediaUrl` 以支持 web dev blob |
| 浅色偏暗 | `global.css` · `VitrineBg.vue` | 多轮提亮 `--color-bg`/surface；减弱 vignette；后加卡片阴影与内高光 |
| 背景纹理 | `VitrineBg.vue` · `global.css` 纹理 token | 网格/亚麻/装饰线 opacity 与 `--grid-line` 等变量上调 |
| 白卡片单调 | `global.css` | `--surface-paper` / `--surface-dots`；masthead/menu/card/chip/panel 伪元素叠层 |
| Pin 无反馈 | `atlas/GiftDetailView.vue` | toast「Pinned to Your pins」；已 pin 显示 Pinned；防重复；可 unpin |
| Log Save 间距 | `ribbon/LogDetailView.vue` | `.log-detail__save { margin-top: 24px }` |
| Settings | `ribbon/SettingsView.vue` | 分区卡片化；**移除 Load demo data** |
| 主题切换器 | `global.css` | `.chip.chip--surface` 覆盖 `.chip--active` → 加 `.chip--surface.chip--active` 高 specificity |

## 根因要点

### 1. 头像无法添加

- `Person.photoUrl` 与 native `pickImagePath` 已有，People 流无 picker UI。

### 2. 浅色「发灰」

- 页面底色与卡片均为近白 + `backdrop-filter` 毛玻璃 → 叠在 VitrineBg 上发闷。
- MORE 区 `panel-glass` + 半透明 menu 尤其明显 → 改实白底并去掉 blur。

### 3. Pin 可重复、无提示

- `GiftDetailView` 仅 `savePin()`，无去重、无 toast、无已 pin 状态。

### 4. 主题 Chip 激活不可见

- `:root[data-theme='light'] .chip.chip--surface`（2 类）优先级高于 `.chip--active`（1 类），激活项与未选几乎同色。

## 修复模式（可复用）

| 场景 | 勿 | 宜 |
|------|----|----|
| h5_shell 选图 | 只接 bridge 不做 UI | 复用 `pickImagePath` + avatar picker 组件 |
| 浅色质感 | 纯 `#fff` 平铺 | 浅灰底 + 白卡片 + 分层 shadow + 弱 paper/dot 纹理 |
| Chip 多 modifier | 只写 `.chip--active` | 写 `.chip--surface.chip--active`；`:root[data-theme='light']` 下同步 color/border |
| Pin 本地 IDB | 每次 uid 新建 | 按 `giftId` 查重；UI 态 + toast |

## 涉及路径（Mockoo-Swift）

```
Mockoo/h5/src/views/people/PersonAvatarPicker.vue
Mockoo/h5/src/views/people/NewPersonView.vue
Mockoo/h5/src/views/people/PersonProfileView.vue
Mockoo/h5/src/views/atlas/GiftDetailView.vue
Mockoo/h5/src/views/ribbon/LogDetailView.vue
Mockoo/h5/src/views/ribbon/SettingsView.vue
Mockoo/h5/src/utils/giftMedia.ts
Mockoo/h5/src/styles/global.css
Mockoo/h5/src/components/VitrineBg.vue
Mockoo/h5/src/components/PersonCard.vue
```

## 验证

- `npm run build:ios` 或 `vue-tsc -b` 通过
- 真机/模拟器：People 选头像 · Atlas Pin toast · Settings 主题三档可见 · Ribbon 新建 log Save 间距

## 导航

- [[索引-Mockoo]]
- [[MOC-cursor-ios-batch]]
