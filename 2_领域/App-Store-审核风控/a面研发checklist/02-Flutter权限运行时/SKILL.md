---
name: check-flutter-permission-runtime
description: >-
  A 面研发 check 第 2 步：检测并修复单个 Flutter iOS 工程的 permission_handler 运行时权限问题。
  Podfile 缺 PERMISSION_* 宏导致 request() 不弹窗直接失败；Dart 相册 isLimited 误判；
  导出误用 photos 读权限；flutter_local_notifications 未 requestPermissions。
  当用户提到「Flutter 权限运行时」「permission_handler 不弹窗」「photosAddOnly」「isLimited」
  「本地通知没授权」「A 面权限修复」时使用。
---

# 02 Flutter 权限运行时

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 `b面合并checklist/01-权限配置` 的区别：本步管 **Dart 运行时请求逻辑 + Podfile 宏使能**；合包 #01 管 **Info.plist 与 A 面备份 diff + 宏与 plist 静态对齐**。

## 检测

### Step 1: 确认依赖

```bash
rg 'permission_handler|image_picker|gal:|record:|flutter_local_notifications' <项目>/pubspec.yaml
```

无 `permission_handler` 且无上述插件 → N/A，跳过本步。

### Step 2: Info.plist 声明

```bash
rg 'NS(Camera|Microphone|PhotoLibrary|PhotoLibraryAdd)UsageDescription' <ios>/Runner/Info.plist
```

Dart 实际用到的权限类型须有对应 `NS*UsageDescription`。缺失 → ❌（先补 plist，再继续本步）。

### Step 3: Podfile PERMISSION_* 宏（核心）

```bash
rg 'PERMISSION_' <ios>/Podfile
rg 'GCC_PREPROCESSOR_DEFINITIONS' <ios>/Podfile -A 6
```

| 情况 | 判定 |
|------|------|
| 用了 `permission_handler` 但 Podfile **无** `PERMISSION_*=1` | ❌ 典型「未申请就失败」 |
| 宏与 Info.plist 不对应 | ❌ |

| 宏 | Info.plist key |
|----|----------------|
| `PERMISSION_CAMERA=1` | `NSCameraUsageDescription` |
| `PERMISSION_MICROPHONE=1` | `NSMicrophoneUsageDescription` |
| `PERMISSION_PHOTOS=1` | `NSPhotoLibraryUsageDescription` / `NSPhotoLibraryAddUsageDescription` |

### Step 4: Dart 权限调用

```bash
rg -n 'Permission\.(camera|microphone|photos|photosAddOnly)\.request' <lib> --glob '*.dart'
rg -n 'Gal\.|putImage' <lib> --glob '*.dart'
rg -n 'flutter_local_notifications|IOSFlutterLocalNotificationsPlugin|requestAlertPermission|requestPermissions' <lib> --glob '*.dart'
```

| 场景 | 正确写法 | 常见错误 |
|------|----------|----------|
| 相册**选图** | `!isGranted && !isLimited` 才拒绝 | 只判 `isGranted` |
| 相册**保存/导出** | 先 `photosAddOnly`，再 fallback `photos`（仅 `isGranted`） | 只用 `Permission.photos` |
| 相机 / 麦克风 | 只判 `isGranted` | — |
| 本地通知（iOS） | init 关闭自动请求时，调度前须 `requestPermissions()` | 从未 request |

## 修复

1. **`<ios>/Podfile`**：在 `post_install` 内、`flutter_additional_ios_build_settings(target)` 之后，按 plist 实际声明追加宏（无对应 key 的不写）：

   ```ruby
   target.build_configurations.each do |config|
     config.build_settings['GCC_PREPROCESSOR_DEFINITIONS'] ||= [
       '$(inherited)',
       'PERMISSION_CAMERA=1',
       'PERMISSION_MICROPHONE=1',
       'PERMISSION_PHOTOS=1',
     ]
   end
   ```

   然后：
   ```bash
   cd <ios> && pod install
   ```

2. **`<lib>` 相册选图**：改为同时接受 `isLimited`：

   ```dart
   final status = await Permission.photos.request();
   if (!status.isGranted && !status.isLimited) { /* 拒绝 */ }
   ```

3. **`<lib>` 保存到相册**（含 `Gal.putImage*` 前）：

   ```dart
   if ((await Permission.photosAddOnly.request()).isGranted) { /* ok */ }
   else if ((await Permission.photos.request()).isGranted) { /* ok */ }
   else { /* 拒绝 */ }
   ```

   保存场景**不接受** `isLimited`。

4. **`<lib>` 本地通知**：若 init 使用 `requestAlertPermission: false`，在首次 `zonedSchedule` / `schedule` 前（且确有提醒要注册时）调用：

   ```dart
   final ios = plugin.resolvePlatformSpecificImplementation<
       IOSFlutterLocalNotificationsPlugin>();
   await ios?.requestPermissions(alert: true, badge: true, sound: true);
   ```

5. 扫描 `--glob '!Pods/**'`，只改 `<lib>` 内实际命中文件；匹配项目命名风格，不引入通用 helper 文件名。

## 案例：87-0706 四包 audit permission_runtime 残留

| 包 | 现象 | 修复 |
|----|------|------|
| Nailoo | `audit_permission_runtime.py` fail | Podfile 补 `PERMISSION_CAMERA=1` · `PERMISSION_MICROPHONE=1` · `PERMISSION_PHOTOS=1` → `pod install` |
| Ordiio | 同上 | 同上 |
| Swaioo | 同上 | 同上 |
| Paiooi | audit 8/8 通过 | —（对照包） |

**验收**：`python3 scripts/audit_permission_runtime.py <项目>` exit 0；真机相机/相册/麦克风各走一次 request。

**来源**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]] §Audit signals

## 提交信息

```
fix(ios): 修复 Flutter 权限运行时请求

- Podfile 补 PERMISSION_CAMERA/MICROPHONE/PHOTOS 宏
- 相册选图接受 isLimited
- 导出改用 photosAddOnly（fallback photos）
- 本地通知调度前 requestPermissions（若适用）
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
