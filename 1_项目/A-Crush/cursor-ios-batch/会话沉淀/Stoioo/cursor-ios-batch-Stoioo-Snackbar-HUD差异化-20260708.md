# Stoioo · Snackbar HUD 主题加强与批次差异化（20260708）

> 组件 `primitives/snackbar` · H5 `showSnack()` · 变体 `hud-rail-toast`

## 背景

Toast 已合并入 snackbar（`snackbar.md` §合并 Toast）。Stoioo 原 `c-rvszp-snack` 与 Naiioo 同质：底部横条 + check/alert + 绿/红边框，未体现拍卖 HUD 视觉锁。

## 方案

| 维度 | 旧 | 新（Stoioo） |
|------|-----|-------------|
| 形态 | 四边圆角细边框 | **左 3px rail** + 右圆角 HUD 条 |
| 图标 | inline mark | 圆形 `__icon` slot |
| 变体 | success / failure（布尔） | success / failure / **info** / **warning** |
| 定位 | `bottom + 80px` 写死 | `--rvszp-snack-anchor`；有 footer-pinned 时 `--above-footer` |
| 动效 | `transition:none` | slide-up `0.22s ease-out` |
| 文案 | 短英文 | 金币不足对齐蓝图（warning + Open Store） |

### API

- `showSnack(msg)` → success
- `showSnack(msg, true)` → failure（向后兼容）
- `showSnack(msg, 'info'|'warning'|…)` → 显式变体
- icon：`check` / `alert` / `mystery` / `coin`

## 产出

| 文件 | 要点 |
|------|------|
| `Stoioo/assets/rvszp_vault/rvszp_entry.htm` | CSS `c-rvszp-snack*` · `SNACK_VARIANTS` / `SNACK_MS` · `showSnack()` |
| `Stoioo/本包视觉锁.json` | `snackSpec`（variant / icons / anchor / motionMs） |
| `data/static/component_kit/primitives/snackbar.md` | §参考实现 Stoioo · 与 Naiioo 差异表 |

## 与他包

| 包 | 形态 |
|----|------|
| Naiioo | `c-zsnar-snack` 圆角横条 · 仅 success/failure |
| Stoioo | `hud-rail-toast` · 四变体 · icon slot |

## 验收

- [ ] 保存 Adapt / 复制口令：success rail + check
- [ ] Bridge 失败：failure rail + alert
- [ ] 金币不足：warning + coin icon，不挡 pinned CTA
- [ ] Script Detail / Adapt 有 footer 时 snack 上移

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-AdaptFlow-Scene-item美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
