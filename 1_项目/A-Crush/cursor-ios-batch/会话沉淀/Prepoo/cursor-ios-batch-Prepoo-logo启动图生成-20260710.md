# Prepoo · Logo/启动图 Agent 生成

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo/`（h5 OC 壳 · 非 `output/` Flutter 批次）  
> 批次：`task.csv` → Prepoo（活跃）

## 背景

用户要求 Agent **直接调用大模型**生成并替换 iOS 资产：Logo **1024×1024**、启动图 **1125×2436**。首轮交付后用户反馈 **Logo 太单调**，要求更有创意，二次迭代后定稿。

## 品牌锚点（Cool Desk Utility）

| Token | 值 |
|-------|-----|
| 主色 | `#0F766E` 深青绿 |
| 强调 | `#F59E0B` 琥珀 |
| 辅色 | `#1D4ED8` 靛蓝 |
| 背景 | `#EEF2F6` / `#DCEEF5` 冷灰蓝纸面 |
| 风格 | 几何工具感 · 禁紫渐变 · 禁暖奶油 AI 审美 |

## 资产交付

| 轮次 | 内容 | 路径 | 规格 · 体积 |
|------|------|------|-------------|
| **v1 Logo** | 单色剪贴板清单 | `AppIcon.appiconset/AppIcon.png` | 1024×1024 · 248KB（pngquant） |
| **v1 启动图** | 冷蓝渐变 + 白卡片 + Prepoo 文案 + 进度条 | `LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 · 168KB |
| **v2 Logo（定稿）** | 书包轮廓 + 叠层清单/信封卡片 + 勾选·$·圆环三符号 | 同上 `AppIcon.png` | 1024×1024 · **400KB** |

### v2 Logo 创意要点

- **书包外框** — 开学备战意象，区别于 v1 纯剪贴板
- **叠层卡片** — 清单、信封、文档，体现「指挥台」层次
- **三功能符号** — 琥珀勾选（清单）· 靛蓝 $（预算）· 青绿圆环（进度）
- **微渐变 + 纸质感** — 保留 Cool Desk Utility，增加立体感

## 技术操作

| 步骤 | 说明 |
|------|------|
| 生成 | Cursor Agent `GenerateImage` · Logo `1:1` · 启动图 `9:16` |
| 启动图尺寸修正 | `9:16` 实际输出 **1024×1536** → Python PIL 等比缩宽 1125 + 上下渐变补边至 **2436** |
| 压缩 | `pngquant --quality=65-85` |
| 验收 | Xcode **Stop → 全量 Run** 冷启动（禁 Hot Restart） |

## 未改

- 启动图内 icon **仍为 v1 剪贴板样式**，未同步 v2 书包 Logo（用户未确认）
- `LaunchBackground.colorset` / `PrepooLaunchStyle.backgroundColor` 已为 `#DCEEF5` 系，未动
- H5 `/splash` 仍为 CSS 占位「P」字，与原生启动图未强制同构

## 关联

- 同系列 Hathoo OC 壳 logo/启动图会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-logo启动图与启动色统一-20260709]]
- 启动闪屏四层同色：[[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
