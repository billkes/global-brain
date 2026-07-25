# Pawioo Home 修复 + 启动闪屏根治 + 流水线 #1–#4（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 触发 | Home 截图三问题（乱码/tab 缺失/布局丑）→ 流水线 #1–#4 对齐 → 启动双闪屏 → 剩一次黑屏 → A+B+C+D 根治 |
| 结论 | 流水线 gate/prompt/layout 已提交；Pawioo H5+Shell 三 commit 已落 Pawioo-Flutter |

## Pawioo 成品修复

### Home 三问题

| 现象 | 根因 | 修复 |
|------|------|------|
| `'">Reference` 乱码 | `onerror` 内嵌 HTML 引号冲突 | `data-fallback-mark` + entry capture-phase error 委托 |
| 底部 tab 缺失 | `renderHome` 未调 `tabBar` + `page--full` | 改 `c-paaow-page` + 末尾 `U.tabBar('')` |
| hub 布局丑 | 48×48 inline + 2 列 3 tile | `homeHexTile()` + `.c-paaow-grid-hex--hub` 三列 |

### 启动闪屏（两次 → 一次黑 → 根治）

**根因链**：LaunchScreen 撤除 ≠ Flutter 首帧；`main()` 阻塞 warm 期间透明层露 `UIWindow` 黑底；`onPageFinished` ≠ GPU 已画 H5；WKWebView 首挂载黑帧。

**根治（A+B+C+D）**

| # | 改动 |
|---|------|
| A | `PaaowFlutterViewController` 在 `loadView` 绑定 LaunchScreen `splashScreenView` |
| B | `AppDelegate` `window.backgroundColor = .clear` |
| C | 立即 `runApp` + `PaaowLaunchVeil`（与 LaunchScreen 同色续接） |
| D | H5 splash 双 `rAF` → `bridge.call('shellReady')` → Flutter 撤遮罩 |

**关键文件**

- `Pawioo/ios/Runner/PaaowFlutterViewController.swift`
- `Pawioo/lib/.../paaow_vault_boot.dart` · `paaow_launch_veil.dart`
- `Pawioo/assets/paaow_vault/paaow_panels/paaow_render.js`（`shellReady`）

## 流水线 #1–#4（A-Crush `billkes/release/2.0.0`）

| # | 内容 | commit |
|---|------|--------|
| 1 | `phase_h5_implementer` entry error 委托 | `518bb72` |
| 2 | `h5_bundle_gate` `_verify_fallback_mark_error_delegate` + 单测 | `501ab71` |
| 3 | `phase_h5_shell_block` hub tile CSS 规范 | `518bb72` |
| 4 | `programming_layout` 老包 retry slot 幂等回填 | `3d2937f` |

另：`designer-deck` index-grid hub 约束 + PM/Auditor prompt（`33b5e5e`）。

## Git 提交

### A-Crush（4 commits）

- `501ab71` H5 bundle gate
- `3d2937f` retry slot 回填
- `518bb72` H5 prompt #1–#4
- `33b5e5e` index-grid hub deck/PM/Auditor

### Pawioo-Flutter（3 commits）

- `b169d2c` H5 Home + shellReady
- `7ef316e` Shell 启动时序
- `a88cc82` 文档同步

## 遗留 / 验证

- 冷启动验证：LaunchScreen 橙 → 无黑缝 → H5 splash
- Hot Restart 仍走 `PaaowVaultBoot._instance` 单例，与冷启动行为可能不同
- `paaow_render.js` 仍为 monolith（PR-B soft warning 未拆屏）
- `.agent-last-run.log` 未提交

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-shell-成品复盘-pr-ab-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
