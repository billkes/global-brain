# Wardio hukess 全链会话 — assets / 全屏背景 / 侧栏对比度（2026-07-03）

## 触发链

1. `/hukess-start` → assets 检测 + Agent GenerateImage  
2. 用户反馈背景仍是「方块」、看不出效果 → 解释用法 + 改全屏半透明  
3. 侧栏截图对比度不足 → 美化 Drawer + 修 Chip/ListTile 选中色  

## 交付总览

| 主题 | 状态 | 说明 |
|------|------|------|
| assets 对齐 | ✅ | 13→7 PNG；6 UNUSED 删；Agent 补图 ×7 |
| 背景全屏化 | ✅ | 居中方块 → `BoxFit.cover` 双层 grain+paper |
| 深浅主题背景 | ✅ | `WrduiThemeuiHub` 分档 opacity + dark `softLight` tint |
| paper 资源重生 | ✅ | 无 vignette 全屏可平铺纸纹 |
| 侧栏对比度 | ✅ | Capsul 胶囊、分组标题、选中项文字 |
| 侧栏美化 | ✅ | Header 卡片、错落 divider、选中左竖条 |

## 1. Assets 对齐（lib-first）

**初筛**：`audit_assets.py` — disk=13 referenced=7 UNUSED=6 MISSING=0

**权威引用** `WrduiAssetuiLane`（7 const）：

| 常量 | 用途 | 可见度 |
|------|------|--------|
| `wrduiShelluiGrainLayer` | GlobalBackground 全屏 grain | 低（18%/14% opacity） |
| `wrduiPaperuiFlatFillAccent` | GlobalBackground 全屏 paper | 低（14%/10%） |
| `wrduiWelcomeuiTaupeScrim` | 仅 Welcome | 中（38% + blend） |
| `wrduiSplashuiOatSplitVeil` | Splash | 高 |
| `wrduiSparklineuiKpiBand` | KPI 图表底带 | 低（20%） |
| `wrduiExportui*Frame` | 导出预览 | 仅导出页 |

**已删 UNUSED**：tab_scene×3、root_grain_layer_ix、icon_raster_wl×2；`assetSlots: []`

**踩坑**：Phase10 三横条占位 MD5 各异仍须 Agent 重做；居中方块 + 6%/14% opacity + 与 surface 同色 → 用户几乎看不出换图。

## 2. 全屏背景（替代居中方块）

**原实现**：`LayoutBuilder` 70% 短边正方形 `BoxFit.contain` @ 14%/10% — 视觉锁旧版 heroVisualMotif。

**新实现** `wrdui_globalui_background.dart`：

- 两层 `_wrduiShelluiTextureLayer`：`BoxFit.cover` 全屏
- `WrduiThemeuiHub` 主题参数：

| 模式 | grain | paper | tint |
|------|-------|-------|------|
| light | 0.18 | 0.14 | 无 |
| dark | 0.14 | 0.10 | `onSurface@0.10` + `BlendMode.softLight` |

**资源**：`paper_wrd_flat_fill_accent` role 改为 `background_fullscreen`，Agent 重生无 vignette 边。

**视觉锁已更新**：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-designer-visual-lock-20260703.md`

## 3. 侧栏对比度 + 美化

**根因**：

- `ChipTheme.labelStyle: onPrimary` 配 `backgroundColor: surfaceContainerHighest` → 浅底白字  
- `ListTile(selected:)` M3 默认选中文字反淡于未选中  
- 分组标题 `outline` 在 oat surface 上过淡  

**修复** `wrdui_drawerui_shell.dart`：

- Header FlowPanel 卡片：圆 logo + 副标题 + **primary 底 onPrimary 字** Capsul 胶囊  
- 分组标题 → `primary` + w700  
- 自定义 `_WrduiDraweruiTile`：选中 `onSurface` w600 + 左 taupe 竖条 + `primaryContainer` 底  
- `WrduiStaggereduiDivider` 分区线；Drawer 右缘细 border  

**全局** `wrdui_themeui_hub.dart`：`chipTheme.labelStyle` → `onSurface`（防其他页 Chip 同色问题）

## 改动文件清单

- `lib/.../wrdui_globalui_background.dart` — 全屏背景层  
- `lib/.../wrdui_themeui_hub.dart` — 背景 opacity/tint + Chip  
- `lib/.../wrdui_drawerui_shell.dart` — Drawer 重构  
- `image_prompts.json` / `.md` — paper role 更新  
- `本包资源布局.json` / `本包维度锁.json` — assetSlots 空  
- `assets/panel_raster_tj/*.png` — 7 live Agent 图  

## 复现命令

```bash
python3 scripts/a_side/audit_assets.py output/Wardio-Flutter/Wardio
python3 scripts/a_side/install_generated.py --force output/Wardio-Flutter/Wardio <gen_dir>
python3 scripts/a_side/audit_placeholders.py output/Wardio-Flutter/Wardio
```

## 关联

- assets 流程：`2_领域/App-Store-审核风控/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`  
- 视觉锁：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-designer-visual-lock-20260703.md`  
- 同类：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-agent-gen-20260703.md`  
- 前序 assets 摘要：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-assets-agent-gen-20260703.md`（本文件 supersede 扩展）

## 项目路径

`cursor-ios-batch/output/Wardio-Flutter/Wardio`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
