# Bakioo 三 Tab 页美化与对比度（2026-07-03）

| 项 | 结论 |
|----|------|
| **对比度根因** | M3 `FilterChip`/`ChoiceChip` 选中 `primary` 底仍用 `onSurface` 字；钱包卡 warning 橙字叠在浅紫渐变上 |
| **修复** | 抽 **`KaibuFilterTagKabiu`**：选中 `onPrimary` + ✓；未选中 `onSurface` + outline 边 |
| **共享组件** | `KaibuEmptyStateKabCardiu` · `KaibuKitchenWalletKabCardiu` · `KaibuHubSectionHeaderiu` |
| **Heatshelf** | 分区标题 + 自定义 filter tag + 斜切空态卡；AppBar 操作 `foregroundColor: primary` |
| **Crumbvault** | segment/filter 全换 tag；空态进斜切卡；多选模式提示条；列表项 **`Padding(bottom: 10)`** 对齐 Heatshelf（2026-07-03 续） |
| **Batchroom** | 补 AppBar + 渐变钱包（quota 半透明白 pill + onPrimary 字）+ 分组菜单单卡 |
| **底栏** | 未选 tab 字色 `onSurface@72%` |
| **文件** | `kaibu_shared_kab_widgets.dart` · 三 hub · `kaibu_theme_kab_hub.dart` chipTheme |

## 导航
- 上级：[[4_归档/会话沉淀-已完成/索引-Bakioo]]
- 归档：[[4_归档/MOC-归档]]
