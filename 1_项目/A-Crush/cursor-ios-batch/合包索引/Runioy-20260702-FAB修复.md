# Runioy Tab Shell FAB 修复（2026-07-02）

## 现象
- Forge Lane「+」FAB、Drill Album「Export week summary」扩展按钮 **底边贴住** bottom nav 顶边，无 ~16dp 呼吸间距
- 子页已写 `floatingActionButton: Padding(bottom: 72)` 仍无效

## 根因（对齐 `Flutter-ui-layout-pitfalls.md` §Tab Shell FAB）
- Shell `FaponVelmTabShellLayer` 有 `bottomNavigationBar`，FAB 却挂在 **IndexedStack 子页** 内层 `Scaffold.floatingActionButton`
- 内层 FAB 参考系为 Tab body 全高，Flutter **不会**自动相对外层 nav 定位；`bottom: 72` 为硬猜高度，非 `_ScaffoldLayout` 行为

## 修复
- **`fapon_velm_tab_shell_layer.dart`**：Shell 单一 `Scaffold` 三件套同屏
  - `body: IndexedStack(...)`
  - `bottomNavigationBar: SafeArea → BottomNavigationBar`
  - `floatingActionButton: _faponShellFab(context)`（tab 0 → `FaponQuellGradientFab`；tab 1 → `Export week summary` pill；tab 2 → null）
  - `floatingActionButtonLocation: FloatingActionButtonLocation.endFloat`
- **`fapon_helm_forge_lane_layer.dart` / `fapon_velm_album_home_layer.dart`**：删内层 `floatingActionButton` 与 `Padding(bottom: 72)`

## 测试
- `test/flows/main_tool_flow_test.dart` 仍 tap `Export week summary` / `Icons.add`（经 Tab Shell）— pass
- `test/pages/drill_album_home_test.dart`：孤立子页测不再断言 FAB（FAB 属 Shell 职责）

## 验收
- 模拟器 **Hot Restart** 后 FAB 浮于 nav 上方 ~16dp
- `flutter test` 相关用例 pass

## 沉淀
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Tab Shell FAB（Runioy 案例 + `bottom: 72` hack 条目）
- `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md` §A 面修复要点

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
