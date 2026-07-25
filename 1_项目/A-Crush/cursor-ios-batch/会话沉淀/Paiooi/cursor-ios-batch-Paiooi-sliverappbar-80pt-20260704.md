# Paiooi · SliverAppBar 80pt solid surface threshold

| 项 | 说明 |
|----|------|
| **验收** | 视觉锁/功能文档：`expandedHeight: 200` + scroll **>80pt** 后 AppBar 背景 opaque **`colorScheme.surface`** |
| **现象** | 仅 `SliverAppBar(pinned, flexibleSpace gradient)` 无 scroll 监听 → 折叠后仍透明或 M3 默认 tint |
| **修复** | `NotificationListener<ScrollNotification>` 读 `metrics.pixels`；`backgroundColor: offset>80 ? surface : transparent`；`surfaceTintColor: transparent`；`forceMaterialTransparency: offset<=80`；hero 态 back/title 用 `onPrimary` |
| **文件** | Paiooi `piaii_band_detail_layer.dart`（audit-extra-8） |
| **勿** | 只靠 `scrolledUnderElevation` 无 threshold；忘记 `forceMaterialTransparency`（M3 仍半透明） |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
