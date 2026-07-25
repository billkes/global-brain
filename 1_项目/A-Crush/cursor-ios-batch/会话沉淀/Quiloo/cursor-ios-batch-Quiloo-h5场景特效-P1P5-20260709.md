# Quiloo · H5 场景特效 P1–P5（20260709）

## 背景

Quiloo 已归档（已从 task.csv 移除）；产出 `output/Quiloo-Swift/Quiloo/`。本会话在 **欢迎页 / 左侧研墨章轨已美化完成** 的前提下，按产品现有路由与功能（非独立 Hub）落实创意参考中的场景动效。

**冻结不改**：`#/welcome` 全套、左侧研墨章轨（滑动/研磨/切章 wash）。

## 已做（本会话前序）

| 项 | 文件/路由 |
|----|-----------|
| P0 预防针（对标 Hathoo） | `PyquyShellConfig` 完整 entry URL；`PyquyRootController` NWPathMonitor + 重试；`PyquyWebViewDeflavor`；H5 `applySafeArea` |
| 品牌资产 | App Icon 1024、LaunchScreen `#FFFBF5`、launch_placeholder |
| 研墨章轨 | `pyquy_entry.htm` — 墨条/墨脉/墨点/侧印/粒子/切章 inkWash |
| 欢迎页 | Ink Pledge 滚动 canvas 墨染 + 钤印门闸 |

## 本会话交付 · P1–P5（`h5_site/pyquy_entry.htm`）

### P1 三章差异化

- **墨痕视差**：`chapterShell` 内 `c-pyquy-chapterParallax`，滚动 `chapterMain` 反向偏移枯笔 SVG 纹理
- **Paths 走墨**：focus / ladder 卡 `ladderTrack` 节点，悬停/触摸 `is-flowing` 逐段填充
- **Drills 环转场**：`#pyquy-desk-ring` 脉冲 + `is-fly` 放大，再 `navigate #/drills/new`
- **Review**：缩略图 3D 微翻；`inkRow-wrap` 左滑露出 Delete

### P2 Compose / Path Detail

- **New Sheet step1**：`brushGate` 下拉设分钟 + `dryInkRing` 枯墨渐变环 + `composeBreath` 10s 呼吸底；仍写入 `durationMin` / `save-drill`
- **Path Detail**：`stepNode` SVG + `is-done` / `is-unlock` 描红解锁

### P3 对比 / 筛选 / 照片

- **拓印显影**：`u-pyquy-rubReveal`（compose / polaroid / compare / review 缩略）
- **Verdict**：笔锋形 `compareHandle` + range 端点阻尼 + handle `left` 同步
- **Filter**：`Tag.is-selected` 角标朱砂「印」

### P4 导出

- 进度卡 `is-scroll-in` 装裱入场；导出 `is-unroll` + `export-seal` 墨印
- 扣币成功 `playCoinMelt`（免费额度不触发）；**业务扣费逻辑未改**

### P5 全局

- `playGlobalRipple`（排除 welcome / 章轨）
- push 二级页 `playPushInk` 径向墨染（章间仍用既有 wash）
- Review 左滑删复用 `delete-drill` 确认流

## 刻意未做

- 独立 Hub 三卡首页
- 真计时 Session 页（`/drills/session`）— 落笔/暂停/冥想降级为 compose 仪式环
- 画圈手势、双指暂停
- 欢迎页 / 章轨二次美化

## 验收

Stop → 全量 Run（非 Hot Reload）。路径：`#/paths` → `#/drills` Log sheet → compose 第 2 步下拉 → `#/compare` → `#/export` → `#/review` 左滑删。

## 关联文件

```
output/Quiloo-Swift/Quiloo/h5_site/pyquy_entry.htm   # 主改动
output/Quiloo-Swift/Quiloo/Quiloo/Pyquy*.swift       # P0（前序）
```

## 待办（后续）

- `功能文档.md` 同步：章轨「研墨滑动」、P1–P5 动效说明；Screen Inventory 仍缺 Session 若产品后续批准
- 发版前 `PyquyShellConfig.entryURL` → prod
- commit / `/hukess-commit` 用户未在本会话要求

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-build-agent-20260709]]
