# Stoioo：骨架屏 Tab 差异化验收与组件规范落盘（20260708）

> 用户验收满意 · canonical 回写 `feedback/skeleton.md`

## 满意点

Tab1 Scripts 与 Tab2 Sessions 首屏骨架「一眼可辨」，且分别镜像 catalog card / session card，批次内不与 Naiioo 三横条同质。

## canonical 续补

**文件**：`data/static/component_kit/feedback/skeleton.md`

| 章节 | 内容 |
|------|------|
| §Tab 差异化验收对照 | Scripts vs Sessions 维度表 · DOM 树 · 验收清单 |
| §参考实现 | `skeletonScriptCard` / `skeletonSessionCard` 尺寸表（120 / 108） |
| 视觉锁对齐 | `sessionsVariant`：`scene-run-row` → **`scene-session-card`** |

## 铁则（复述）

- 每 Tab 独立 `skeleton*Page()` builder
- 两阶段 reveal（禁同帧 skeleton+content）
- shimmer 走包 token（`bid-green-scan`）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
