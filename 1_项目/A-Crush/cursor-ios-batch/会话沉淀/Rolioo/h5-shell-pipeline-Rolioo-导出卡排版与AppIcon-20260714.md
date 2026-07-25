# Rolioo · 导出卡排版与 AppIcon 修复

> 2026-07-14 · 活跃包 · `h5_swift_shell` · `output/Rolioo-Swift/Rolioo` · batch B0714-03

## 诉求

1. 导出预览卡仍**拥挤、文案偏小** — 只加大字号与区块间距，**不改视觉风格**（颜色、面板、渐变、VS 章等）。
2. Archive 报错：`AppIcon.appiconset/AppIcon.png` 为 **870×870**，应为 **1024×1024**。

## 导出卡（`h5/src/lib/exportScoreCard.ts`）

### 间距

| 常量 | 前 → 后 |
|------|---------|
| `EXPORT_CARD_HEIGHT` | 2160 → **2820** |
| `sectionGap` | 48 → 68 |
| `duelH` | 360 → 420 |
| `rowH` / `rowGap` | 108/20 → 136/28 |
| `crownChipH` / `crownGap` | 72/16 → 92/24 |
| `championH` / `tallyH` / `deltaH` | 76/60/96 → 92/76/112 |
| 各段 `y +=` 间隙 | 统一 +12～16 |

### 字号（约 +20～25%）

- 标题 50→56，日期 18→22，小节标签 17→22
- HEAD TO HEAD 40→48，对决分数 72→**84**
- 皇冠芯片、KEY STATS、汇总 pill、Delta 芯片、页脚同步放大

### 预览

- `ExportView.vue`：`aspect-ratio: 1080 / 2820`（与 `EXPORT_CARD_HEIGHT` 一致）

### 关联（本会话前序）

- Compare 页（`ListView.vue`）已对齐导出卡风格
- Save 超时：去掉 `writeFile` 双传，改单步 `saveImage` + JPEG 压缩（`ExportView.vue`）

## AppIcon

- **根因**：`ios/.../AppIcon.png` 被压成 870×870
- **修复**：用 `design_assets/boot-v2/AppIcon.png`（原生 1024×1024）覆盖，**非 upscale**
- **真源**：`design_assets/boot-v2/AppIcon.png` 应作为后续同步源

## 验证

```bash
cd output/Rolioo-Swift/Rolioo/h5 && npm run build   # TS/transform ✓（public/assets 缺目录时 vite out 可能 ENOENT，与本次改动无关）
# Xcode Archive：AppIcon 尺寸校验应通过
# 模拟器：Export 页 Live preview 滚动查看全卡
```

## 关键路径

| 用途 | 路径 |
|------|------|
| 导出卡绘制 | `h5/src/lib/exportScoreCard.ts` |
| 导出预览 | `h5/src/views/ExportView.vue` |
| Compare | `h5/src/views/ListView.vue` |
| 维度数据 | `h5/src/lib/runStats.ts` |
| AppIcon 真源 | `design_assets/boot-v2/AppIcon.png` |
| xcassets | `ios/Rolioo/Assets.xcassets/AppIcon.appiconset/` |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
