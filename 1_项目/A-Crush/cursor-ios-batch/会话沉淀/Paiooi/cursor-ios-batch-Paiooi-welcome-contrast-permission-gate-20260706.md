# Paiooi — 欢迎页对比度美化 + 权限并发崩溃修复（2026-07-06）

## 1. 欢迎页对比度不足

| 项 | 说明 |
|----|------|
| **现象** | 副标题「Track formaldehyde bands…」浅灰叠几何背景几乎不可读；底部协议区与背景混在一起；主按钮白字叠青色对比度偏低 |
| **根因** | 副标题用 `colorScheme.outline`；全页几何图案 15% 不透明；操作区无实心底；`PiaiiPrimaryiiButton` 浅色模式 `onPrimary` 为白 |
| **修复** | ① 自上而下 `surface` 渐变遮罩减弱图案干扰 ② 欢迎路由 `piaiiShowiiPattern: false` ③ 品牌 hero（eco 渐变方块 + 阴影）④ 副标题改 `onSurface` 78% + `w500` ⑤ 底部半透明白卡片承载协议 + Continue ⑥ 复选框触控区 44×44 ⑦ 协议链接下划线 ⑧ 主按钮浅色模式深色字 + 深蓝渐变末端 `#0077B6`；禁用时 42% 透明度 |
| **文件** | `piaii_welcome_layer.dart`、`piaii_shared_glyphs.dart`（`PiaiiPrimaryiiButton`）、`piaii_splash_layer.dart` |

## 2. 权限并发 `ERROR_ALREADY_REQUESTING_PERMISSIONS`

| 项 | 说明 |
|----|------|
| **现象** | Reading Detail 点「Meter photo」/「Ref chart」崩溃：`PlatformException(ERROR_ALREADY_REQUESTING_PERMISSIONS, …)` |
| **堆栈** | `piaii_reading_detail_layer.dart` `_piaiiPickiiPhoto` → `Permission.request()` |
| **根因** | 连点或跨入口同时调 `permission_handler` 的 `.request()`；iOS 不允许重叠弹窗 |
| **修复** | 新增 `PiaiiPermissioniiMeshGate`（`piaii_mesh_gate/piaii_permission_mesh_gate.dart`）：全局串行队列；先读 `status`（已 granted/limited/permanentlyDenied 则跳过 request）；捕获 `ERROR_ALREADY_REQUESTING_PERMISSIONS` 后 delay 400ms 再读 status。`_piaiiPickiiPhoto` 加 `_piaiiPickiiBusy` 防抖。相机/相册/麦克风/保存相册入口统一走网关 |
| **文件** | `piaii_permission_mesh_gate.dart`、`piaii_reading_detail_layer.dart`、`piaii_modal_sheets.dart`、`piaii_export_countdown_layer.dart`、`piaii_recap_layer.dart` |
| **跨项目** | 见 [[2_领域/iOS-Flutter-开发/Flutter-permission-runtime-pitfalls]] §并发 request |

## 验收

- 欢迎页副标题与协议正文清晰可读；未勾选 Continue 置灰
- Reading Detail 连点选图按钮不崩溃；权限弹窗只出现一次

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
