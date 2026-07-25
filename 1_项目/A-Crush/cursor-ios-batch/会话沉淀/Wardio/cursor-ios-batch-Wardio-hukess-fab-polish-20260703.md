# Wardio hukess — Shell FAB 美化 + 显示时机（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

---

## 交付

| 项 | 做法 |
|----|------|
| **FAB 视觉** | 新增 `WrduiShelluiFab`：primary→secondary 渐变 · 半透明白 icon 槽 · hard shadow · pill 圆角 |
| **显示时机** | Shell 层 **`_wrduiShowuiFab`**：仅 **BlendDesk tab (index 0)** 且 **drawer 未打开**；PulseGrid / Capsule Cove / drawer 打开 → null |
| **层级** | 对齐视觉锁 §Shell FAB：单一 Scaffold 挂 FAB，勿嵌 IndexedStack 子页 |
| **测试** | `Key('wrdui_shell_new_look_fab')` tap；断言同步 BlendDesk 新文案 `No looks for Summer` / `1 looks · Summer` |

## 改动文件

- `lib/.../wrdui_sharedui_widgets.dart` — `WrduiShelluiFab`
- `lib/.../wrdui_drawerui_shell.dart` — `onDrawerChanged` + 条件 FAB
- `test/flows/main_tool_flow_test.dart`

**触发链**：`/hukess-start`（assets 检测 + 欢迎页上下文）→ 美化 FAB / 合适时机显示 → 测绿 → `/hukess-end`。

**验收**：`flutter test test/flows/main_tool_flow_test.dart` pass。

## 关联

- oat+taupe 包 FAB 用 **渐变 pill + onPrimary 前景**，勿裸 `FloatingActionButton.extended` 仅设 backgroundColor（对比度陷阱见 `Flutter-ui-layout-pitfalls.md` §Braoio FAB）
- drawer shell 打开侧栏时 **隐藏 FAB**，避免与 drawer 叠层
- 空态仍保留 **Add First Look + FAB** 双入口（Getting Started 面板文案「Or tap New Look below」）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
