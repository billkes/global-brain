# Naiioo：H5 Drawer 侧栏 Art Deco 精修（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · 视觉锁 `drawer_with_dividers` · Terminal dark + Poiret One / Didact Gothic。

## 背景

侧栏（`navigation/drawer`）原为平铺分区标题 + 裸 SVG 链接，与已美化的 Coin Store（`.c-zsnar-store-hero`、gold 描边、渐变）及 `视觉蓝图.md` §Navigation Pattern 脱节。

## 改动摘要

### `zsnar_core.js`

| 项 | 内容 |
|----|------|
| 结构 | `drawerHtml()` 拆为 header（品牌 mark + wordmark/tagline + 紧凑 coin 卡）+ 可滚动导航 + footer 版本号 |
| 导航项 | `drawerNavItem()`：`c-zsnar-icon-wrap` + title/subtitle；分区 `drawerSection()` + `c-zsnar-divider--drawer` |
| 路由 | 补 **Export Stats Card**（`export-nav` + 当月 `yyyyMm`）；REPORTS 区对齐蓝图 |
| 高亮 | `drawerRouteActive()` + `c-zsnar-drawer__link--active`（含 inspiration/ledger 子路由） |
| 交互 | 统一 `closeDrawer()`；修复 `nav` / `store-open` / `export-nav` 后 **scrim 未隐藏** |

### `zsnar_baseline.css`

- scrim：渐变 veil（对齐 store modal）
- drawer 面板：gold 右边框、radial green + surface 渐变、flex 列 + `__scroll` 内滚（scrollbar 仍 hidden）
- header：品牌 band + 装饰圆环；wallet 卡复用 store hero 视觉语言
- 导航行：64px、`--active` 左 primary inset + 浅绿底、150ms press scale

## 合规

- `audit_h5_deflavor_baseline.py` PASS（未改 L0 reset；drawer panel 无 `stopPropagation`）
- 仍用 `c-zsnar-*` kit 类；宽度 `min(300px, 85vw)` 对齐 `本包视觉锁.json` `drawerWidth: 300`

## 反模式（本包教训）

- drawer 分区标题用 22px Poiret 大标题 — 应改为 **labelMedium 11px uppercase** 作 kicker，Poiret 留给品牌 wordmark
- Coin Store 链接与 Settings 共用 `route:/settings` 会导致 **双 active** — store 项勿绑 settings 路由
- 仅 `remove('--open')` 不设 `scrim.hidden` → 遮罩残留挡点击

## 可复用模式（h5_shell drawer-first）

1. Header 镜像 Welcome/Store 品牌（mark + displaySmall + 余额 hero 缩版）
2. 导航项对齐 `list_row` 语义：icon-wrap 40×40 + titleMedium + body 副标题
3. 与 tab 根路由同步 active；次级页（detail/compare/export preview）按 path 前缀匹配
4. 凡关闭 drawer 的路径统一 helper，与 store modal 打开互斥

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]（Flutter drawer 精修 §Braoio — 概念可对读，实现层不同）
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
