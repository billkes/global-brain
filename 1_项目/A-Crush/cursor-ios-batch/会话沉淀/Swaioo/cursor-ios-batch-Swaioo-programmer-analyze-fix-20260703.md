# Swaioo Programmer Analyze Fix（2026-07-03）

## 现象

`flutter analyze` 10 条 error，集中在 4 文件。

## 根因与修复

| 错误 | 根因 | 修复 |
|------|------|------|
| `undefined name 'child'` @ rhythm tab | `SliverChildListDelegate` 内误写 `child:`（非合法 delegate 项） | 改 **`SliverToBoxAdapter`** 包横向 chip `Row` |
| `padding` isn't defined @ weekflow | **`CustomScrollView` 无 `padding` 命名参数** | 各 sliver 外包 **`SliverPadding`** |
| `SwuvaNeumorphicuvWell` undefined @ shared widgets | 同文件 **`export` 不使本库可见** 被 export 的类 | **`export` + `import` 同一 dart 文件** |
| `swuvaChild` missing / `child` undefined @ router | 混淆命名：`SwuvaGlobaluvBackground` 用 **`swuvaChild`** 非 `child` | 路由 builder 改 `swuvaChild: swuvaPage` |

## 自检

- `rg "SliverChildListDelegate.*child:" lib/` 应为 0
- `rg "CustomScrollView\(\s*padding:" lib/` 应为 0
- 共享 barrel 若 `export` 背景 widget，本文件自用须 **`import` 同路径**
- 批次混淆前缀 widget：路由/push 包装层参数名与类定义一致（`swuvaChild` 等）

## 案例

Swaioo `swuva_rhythm_uv_pack_tab.dart` · `swuva_weekflow_uv_tab.dart` · `swuva_shared_uv_widgets.dart` · `swuva_app_uv_router.dart`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
