# Flutter iOS 权限运行时踩坑（跨项目）

> Podfile 宏 + `permission_handler` 运行时行为。A 面 checklist：`2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL.md`。

---

## Podfile 缺 PERMISSION_* 宏 → 永不弹系统窗

| 项 | 说明 |
|----|------|
| **现象** | 直接 `No photos permission` / 业务层 snack，**系统授权 Sheet 不出现** |
| **根因** | Info.plist 有键但 **Podfile 无 `GCC_PREPROCESSOR_DEFINITIONS`** 对应 `PERMISSION_*` 宏 |
| **修复** | 四宏 **CAMERA / MICROPHONE / PHOTOS / PHOTOS_ADD_ONLY** → `pod install` + **全量 rebuild**（热重载不够） |
| **案例** | Fanioo · Wardio · Paiooi `permission-runtime`（2026-07-03–04） |

---

## Gallery 选图：isGranted || isLimited

| 项 | 说明 |
|----|------|
| **现象** | iOS 14+ 用户选「选中的照片」后业务仍判无权限 |
| **根因** | 只查 `PermissionStatus.granted`，忽略 **limited** |
| **修复** | 选图前 `status.isGranted || status.isLimited`；拒绝时引导 Settings |
| **案例** | Fanioo · Paiooi · Wardio（2026-07-03–04） |

---

## 保存到相册：photosAddOnly → photos fallback

| 项 | 说明 |
|----|------|
| **现象** | `gal.putImage` / Photos save 失败但 limited 可读 |
| **根因** | **保存不接受 limited**；须完整 photos 权限 |
| **修复** | 先 `Permission.photosAddOnly`；失败 fallback `Permission.photos`；仍失败 snack + 不扣费 |
| **案例** | Fanioo · Paiooi · Wardio（2026-07-03–04） |

---

## 麦克风：录音 sheet 打开前须 request

| 项 | 说明 |
|----|------|
| **现象** | 录音按钮无响应或静默失败 |
| **根因** | 未在 UI 入口调 `Permission.microphone.request()` |
| **修复** | sheet `initState` 或 tap 前 request；拒绝时 inline 提示 + 禁用 Record |
| **案例** | Paiooi `voice-recorder-overlay`（2026-07-04） |

---

## 并发 request → ERROR_ALREADY_REQUESTING_PERMISSIONS

| 项 | 说明 |
|----|------|
| **现象** | 连点选图/录音或跨页面同时 `Permission.*.request()` → 未捕获 `PlatformException`，App 红屏或日志崩溃 |
| **根因** | `permission_handler` iOS 原生层同一时刻只允许一个权限弹窗 |
| **修复** | ① 全局串行网关（`Future` 链排队）② 先 `status` 再 `request` ③ UI 层 busy 防抖 ④ 捕获 `ERROR_ALREADY_REQUESTING_PERMISSIONS` 后 delay 再读 `status` |
| **案例** | Paiooi `welcome-contrast-permission-gate`（2026-07-06）— `PiaiiPermissioniiMeshGate` |

---

## 关联

- B 面权限配置：`2_领域/App-Store-审核风控/b面合并checklist/01-权限配置/SKILL.md`
- 单包会话：`1_项目/A-Crush/cursor-ios-batch/_sessions/*/cursor-ios-batch-*-permission-runtime-*.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
