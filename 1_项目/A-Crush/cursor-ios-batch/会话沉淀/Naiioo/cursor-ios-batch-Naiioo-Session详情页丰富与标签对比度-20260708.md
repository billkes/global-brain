# Naiioo：Session 详情页丰富与标签对比度（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · 路由 `#/ledger/:sessionId` · Ledger 列表行 `#/ledger`。

## 背景

用户反馈 Session 详情页内容过少、删除弹窗与页面需美化、删除图标语义不对；随后补充 `upcoming` 状态标签与 Ledger 列表「3s voice」音频时长标签在浅色模式下对比度不足（深绿底 `#1F6F3D` + 深色字 `#0D1117`）。

## 改动摘要

### `zsnar_panels/zsnar_core.js`

| 项 | 内容 |
|----|------|
| 图标 | 新增 `zsnar-mark-trash`；AppBar 删除与确认弹窗改用垃圾桶 |
| 弹窗 | `showConfirm` 支持 `variant: 'destructive'`；Delete 用 `c-zsnar-btn--danger`，Cancel/Delete 横排 |
| 详情页 | `renderSessionDetail` 重构：Hero + 统计行 + 色号卡 + 匹配造型 + 照片/语音区（含空态）+ 护理建议 + 同沙龙历史 |
| 辅助函数 | `inferStyleFromShade` / `matchDesignForSession` / `sessionDetailPhotosSection` / `sessionDetailVoiceSection` / `sessionDetailAftercare` / `sessionDetailRelated` 等 |
| 标签 | `sessionStatusTag` 输出 `c-zsnar-tag--upcoming|completed|favorite` 修饰类 |

### `zsnar_marks.svg`

- 同步新增 `zsnar-mark-trash` symbol

### `zsnar_baseline.css`

| 项 | 内容 |
|----|------|
| Token | `--zsnar-on-primary-container`（浅 `#FFFFFF` / 深 `#E6EDF3`） |
| 弹窗 | `.c-zsnar-modal--destructive`、`.c-zsnar-modal__icon--danger` |
| 详情页 | `.c-zsnar-session-detail__*` 全套（stats / shade-card / design / empty-card / aftercare / related） |
| 标签 | `.c-zsnar-tag` 改白字深绿底；状态修饰 `--upcoming|--completed|--favorite` |
| 徽章 | `.c-zsnar-badge` 改 `color: var(--zsnar-on-primary-container)`；列表 `.c-zsnar-list-row__tags .c-zsnar-badge` 加粗 |

## 根因（对比度）

`primary-container` 作背景时，**禁止**配 `on-surface` 作前景 — 浅色模式下二者均为深色，WCAG 不达标。应使用 `on-primary-container` 或 chip-selected-fg 类浅色前景。

## 合规

- 确认框走 `document.body` portal，未用 `alert/confirm`
- 交互元素均 `c-zsnar-*` kit 类 + `button type="button"`
- `audit_h5_deflavor_baseline.py` PASS

## 反模式（本包教训）

- 状态/时长徽章勿 `background: primary-container` + `color: on-surface`
- Session 详情勿大量内联 `style="margin:16px"` — 应用 BEM 区块 + 空态占位填满纵向空间
- 删除操作用 `zsnar-mark-alert` 语义错误 — 应用 trash + destructive 弹窗变体

## 可复用模式（h5_shell 详情页）

1. Hero（金绿渐变 + swatch + chips）+ 三格 stat tile + 分区 section-label
2. 数据派生：`inferStyleFromShade` → `SEED_DESIGNS` 匹配 + `AFTERCARE_TIPS` 静态表
3. 媒体空态：dashed border + icon-wrap + 引导文案（照片/语音统一语言）
4. 列表行双标签：`sessionStatusTag` + `c-zsnar-badge` 共用 `on-primary-container` 前景 token

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
