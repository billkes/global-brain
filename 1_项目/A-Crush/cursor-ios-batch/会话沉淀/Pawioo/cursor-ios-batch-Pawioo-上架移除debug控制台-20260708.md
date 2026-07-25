# Pawioo · 上架前移除 debug 控制台（2026-07-08）

## 背景

用户准备提审上线，需定位并移除 H5 壳内所有 debug 控制台相关代码。

工作区：`/Users/ios-dev/Desktop/projects/Pawioo-H5`（分支 `feature/ios_1.0.0内购`）。Pawioo 已归档，不在活跃 `task.csv`。

## 排查结论

| 类型 | 路径 | 上线风险 |
|------|------|----------|
| **Eruda 移动端面板** | `Pawioo/assets/paaow_vault/debug/eruda.js` | 资源已打进包（~500KB），但 **未接入** `paaow_entry.htm`（无 `<script src="./debug/eruda.js">` / `eruda.init()`）；Release 不会出现浮层 |
| **商店滚动诊断** | `paaow_core.js` · `debugStoreScroll` / `setStoreScrollDebug` / `paaow_debug_store` | 默认关闭；仅 `localStorage.paaow_debug_store === '1'` 时向 WebView console 打日志 |
| **Flutter debug banner** | `paaow_bay_ao_root.dart` | 已 `debugShowCheckedModeBanner: false`，无需改 |

Git 历史：`c9b7a33 chore(h5): 添加 eruda 调试资源路径（未接入 entry）`。

## 已执行清理

1. 删除 `assets/paaow_vault/debug/eruda.js` 及 `debug/` 目录
2. `pubspec.yaml` 移除 `assets/paaow_vault/debug/` 声明
3. `paaow_core.js` 移除 `isStoreScrollDebug` / `setStoreScrollDebug` / `debugStoreScroll` 及 `refreshView` 内调用（约 115 行）
4. `demo_mock/manifest.json` 的 `clearLocalStorageKeys` 移除 `paaow_debug_store`

## 提审自检

- [ ] `paaow_entry.htm` 无 eruda 两行脚本（维持现状即可）
- [ ] 全仓 `rg eruda|debugStoreScroll|paaow_debug_store` 无命中
- [ ] Release 构建后包体不再含 `debug/eruda.js`

## 关联规范

Eruda 仓库 canonical 源与插删流程见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-eruda-h5-debug-20260707]]。

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
