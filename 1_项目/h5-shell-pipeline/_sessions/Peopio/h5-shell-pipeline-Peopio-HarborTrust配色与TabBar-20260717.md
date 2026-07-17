# Peopio — Harbor Trust 全项目配色 + TabBar 美化

## 结论

全项目配色从「Teal Ink + Coral Glance」切换为 UUPM **Harbor Trust**（信任青绿 + 宝蓝）；底部导航改为毛玻璃 Dock + 激活态胶囊图标。

## 配色定稿（UUPM color）

| Token | Light | Dark |
|-------|-------|------|
| primary | `#0F766E` | `#2DD4BF` |
| secondary | `#14B8A6` | `#14B8A6` |
| accent | `#0369A1` | `#38BDF8` |
| background | `#F0FDFA` | `#042F2E` |
| gift tile | `#D97706` | `#FBBF24` |

礼物标签走 `--beydd-tile-gift`，不再占 accent（accent 留给 Glance CTA / sapphire）。

## TabBar

- 毛玻璃 `backdrop-filter` + 顶缘高光阴影
- 激活项：图标区胶囊 pill + 字重加粗
- 触控高度 ≥44px；栏高 60px
- 去掉旧顶条 `::before` 指示器

## 落点

- `h5/src/styles/global.css`（THEME + tabbar）
- `h5/src/components/TabBar.vue`
- `h5/src/styles/kit.css` / `page-kit.css`（Circle 三色 + gift tag）
- `本包视觉锁.json` / `视觉蓝图.md`
- `LaunchBackground.colorset` + Swift 注释

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
