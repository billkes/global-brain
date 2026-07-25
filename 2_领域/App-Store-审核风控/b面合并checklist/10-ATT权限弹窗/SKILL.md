---
name: check-att-popup
description: >-
  B 面合包 check 第 10 步（run Step 6 已写 ATT 文案后增量）：Release 链路 requestTrackingAuthorization、
  切 root 顺序（先 ATT 后 changeRoot）、主线程切页。缺静态三项时仍补 plist/Podfile。
---

# 10 ATT 权限弹窗检测

> 路径约定见主 `SKILL.md`。**默认：必须有 ATT 弹窗。**  
> **跑完 run 后定位**：Step 6 已生成 `NSUserTrackingUsageDescription` + Podfile 宏；本步 **不重复写文案**，查 **Release 链路 + 切 root 顺序 + 主线程**。

## 检测

### Step 0: 静态三项（流水线通常已满足，快速复核）

```bash
rg 'NSUserTrackingUsageDescription' <合并>/ios/Runner/Info.plist
rg 'PERMISSION_(TRACKING|APP_TRACKING_TRANSPARENCY)' <合并>/ios/Podfile
rg -n 'requestTrackingAuthorization|requestTrackingAuthorizationWithCompletionHandler' <B面代码> --glob '*.{swift,m}'
```

三项齐全仅 ✅ 必要条件；**不能**因 Step 6 已写文案而跳过 Step 4/5。

### Step 1: 搜索 ATT 弹窗调用

```bash
cd <合并>
rg -n 'requestTrackingAuthorization|ATTrackingManager|AppTrackingTransparency' \
   lib ios \
   --glob '!_original_a_side/**' --glob '!Pods/**' --glob '!build/**' --glob '!Flutter/ephemeral/**'
```

| 调用 | 能否弹窗 |
|------|---------|
| `ATTrackingManager.requestTrackingAuthorization { ... }` | ✅ |
| `Adjust.requestTrackingAuthorization(completionHandler:)` | ✅（Adjust 4.x Swift 正确写法，见 §修复 1） |
| `Adjust.requestTrackingAuthorization { ... }`（trailing closure） | ❌ Swift 编译失败 |
| Flutter `AppTrackingTransparency.requestTrackingAuthorization()` | ✅ |
| 仅 `trackingAuthorizationStatus` 查询 | ❌ 不算 |

### Step 2: 静态判定

| 情况 | 判定 |
|------|------|
| Release 链路上有 `request*Authorization` 调用 | ✅ 必要条件 |
| 调用仅存在于 `#if DEBUG` 块内 | ❌ Release 不会弹 |
| 无任何 `request*Authorization` 调用 | ❌ |

### Step 3: 复查 Info.plist 与 Podfile

（同 Step 0；文案 App 名见 #1，此处不重复生成 ATT 文案。）

### Step 4: 链路可达性（**有调用仍可能不弹，必查**）

静态三项齐全 ≠ 真机能弹。在 `<B面代码>` 中沿 Release 启动链追到 `requestTrackingAuthorization`，确认**不会被 guard 静默跳过**。

#### 常见反模式（❌）

| 反模式 | 现象 |
|--------|------|
| ATT 与 Adjust App Token 绑死 | `guard concertMemo/aj_token 非空 else { return }` 写在 `requestTrackingAuthorization` **之前** → config 未下发 token 时整段跳过 |
| `needsRegister == false` 挡 ATT | 仅 `needsRegister: true` 才调 ATT → WebView / pulseCurve 等登录路径永不弹 |
| 策略成功后立刻切 root | 审核包或进 B 面 Web 时 **同步** `changeRootViewController` / `rootViewController =` **早于** ATT 完成 → 弹窗被顶掉 |
| ATT 回调里后台线程切 root | `notifyAttFlowFinished` / `changeRootViewController` 在 `com.apple.root.default-qos` 执行 → `SIGABRT`，栈含 `UIWindow setRootViewController` + `UIKeyboardSceneDelegate` |
| 仅查询 status 不调 request | 代码「看起来有 ATT」实际从未 request |

#### 正常逻辑（✅）

```
策略成功 (.themeDark 等)
  → requestTrackingAuthorization（不依赖 aj_token）
  → ATT 回调
  → 有 aj_token 才 Adjust.appDidLaunch
  → 再切 A 面 Flutter / 进 B 面 Web
```

#### 日志验收（真机 Release）

策略成功后应出现类似日志（项目可自定前缀）：

```
[ATT] requestTrackingAuthorization tokenLen=...
[ATT] completed status=...
```

| 日志 | 含义 |
|------|------|
| 有 `Strategy成功` 但**无** `[ATT] request` | 调用被 guard 跳过 → ❌ |
| 有 `request` 无 `completed` | 可能被切 root 打断或系统未回调 → ⚠️ |
| 有 `completed` 后 App 闪退 / `Lost connection` | 查 `~/Library/Logs/DiagnosticReports/Runner-*.ips` 是否后台线程 `setRootViewController` → §修复 6 |
| 有 `completed` 但用户未见弹窗 | 设备已选过 ATT / 系统关闭跟踪 / 模拟器 → 查设置，非代码 |

**测试前提**：删 App 重装，或 设置 → 隐私与安全性 → 跟踪 重置该 App；优先真机 iOS 14+。

### Step 5: 切 root 顺序静态检测（**Step 6/10 不查，必做**）

在登录/策略成功分支（如 `*SortKeyword*` / `*Login*` / `*Route*` VC）找 ATT 与切 root 的**相对顺序**：

```bash
# 找策略路由方法，人工读 changeRoot / requestTracking 先后
rg -n 'changeRootViewController|rootViewController\s*=' <B面代码> --glob '*.{m,swift}'
rg -n 'requestTrackingAuthorization|vnUpdateSavedLookEntry|vnCountKeyword' <B面代码> --glob '*.{m,swift}'
```

| 模式 | 判定 |
|------|------|
| 先 `requestTracking*`（或包在带 `done:` 回调的 ATT 门控里），**回调内/后**再 `changeRoot` / 进 Web | ✅ |
| 先 `changeRootViewController` 或 `window.rootViewController =`，**再**调 ATT 入口 | ❌ |
| B 面：先 ATT 门控，**同步**切 Web（未等 ATT `done`） | ❌ |

**Treloo 实案（2026-07-01）**：A 面分支先 `changeRootViewController` 再 ATT → 审核包不弹；修复为 ATT `done` 回调后再切 root。B 面同理：进 Web 须等 ATT 回调。  
**Petloo 实案（2026-07-01）**：`KoPortalCtrl` 路由表同反模式 → `ko_initTrackingWithDone:` + `AppDelegate.m` 主线程 `endEditing`（`ecccbd8`）。  
**Runioy 实案（2026-07-02）**：`FaponHelmWeeklyTargetDonutView` 同反模式 → `faponToggleCheckpointCell:done:` 回调内再 `changeRootViewController` / 进 Web（`8cee4fe`）；Step 10 误改 AppDelegate `进入A面了id=` → #13 `fc29627` 恢复。

**修复模板（OC）**：ATT 入口增加 `done` block → 在 `vnComposeExportFrameLayoutAr` 等 ATT 完成回调（主线程）里再切 root / 进 Web；`changeRootViewController` 内 `dispatch_async(main)` + `endEditing:YES`。

---

## 修复

缺哪项补哪项；**配置齐全仍不弹**时按 Step 4 反模式修复。

### 1. 缺调用 / Release 不可达 / Adjust Swift API

在 Adjust 初始化**之前**恢复 ATT 请求（iOS 14+），或原生 `ATTrackingManager.requestTrackingAuthorization`。确保不在 `#if DEBUG` 内。

**Adjust 4.38.x（Annioo 实案）：** ObjC 为 `requestTrackingAuthorizationWithCompletionHandler:`，Swift **不能**用 trailing closure：

```swift
// ❌ Swift 编译错误：Instance member ... Extra trailing closure
Adjust.requestTrackingAuthorization { status in ... }

// ✅
Adjust.requestTrackingAuthorization(completionHandler: { status in
    print("[ATT] completed status=\(status)")
    ...
})
```

### 2. 缺 Info.plist / Podfile 宏

- 补 `NSUserTrackingUsageDescription`，文案含 A 面 App 名
- 补 `PERMISSION_TRACKING=1` 与 `PERMISSION_APP_TRACKING_TRANSPARENCY=1`，然后 `cd ios && pod install`

### 3. Flutter 插件路径

若用 `app_tracking_transparency`，确保 `pubspec.yaml` 有依赖并在合适时机调用。

### 4. **ATT 与 Adjust 解耦**（Idoloo 等 Redux 合包典型修复）

归因类（如 `VenueDataRepository` / `KoAdjustService`）中：

```swift
// ❌ 错误：没 token 连 ATT 都不请求
guard !themeCorner, !concertMemo.isEmpty else { return }
Adjust.requestTrackingAuthorization { ... Adjust.appDidLaunch ... }

// ✅ 正确：ATT 与 token 分离（回调内须主线程 notify，见 §6）
guard !attRequested else { return }
attRequested = true
let token = concertMemo ?? ""
Adjust.requestTrackingAuthorization(completionHandler: { status in
    notifyAttFlowFinished()           // 内部必须 DispatchQueue.main.async
    guard !token.isEmpty else { return }
    Adjust.appDidLaunch(...)          // 仅有 token 才初始化 Adjust
})
```

同时去掉 `needsRegister` 等对 ATT 的额外 gate（`needsRegister` 可保留给 OAuth / FB 初始化，但不应阻止 ATT）。

**Redux middleware 典型写法（Nibioy / Annioo 2026-06-29；Knitio 2026-06-30 同模式）**——策略成功 action 同时带 `needsRegister`：

```swift
// ❌ 后台登录 needsRegister:false 时整段跳过，ATT 永不弹
if case let .qeClipFieldId(_, needsRegister) = action, needsRegister {
    qeComputeFosterAge(store: store)   // ATT
    qeSortBySeverity(store: store)     // FB
    return
}

// ✅ ATT 策略成功即请求；FB 仍可按 needsRegister 门控
if case let .qeClipFieldId(_, needsRegister) = action {
    qeComputeFosterAge(store: store)
    if needsRegister {
        qeSortBySeverity(store: store)
    }
    return
}
```

### 5. **切 A 面 / 进 B 面 Web 须等 ATT 回调**

登录页 VC（如 `OutfitItemModel` / `KoLoginViewController`）中，审核切 Flutter、进 B 面 Web **不要同步**改 `rootViewController`：

```swift
// 策略成功分支
deferRootSwitchUntilAtt { self.switchToFlutter() }
deferRootSwitchUntilAtt { self.presentWebShell() }

// 归因类提供
func whenAttFlowFinished(_ block: @escaping () -> Void) { ... }
```

ATT 回调里 `notifyAttFlowFinished()`，再执行已注册的切页 block。

### 6. **ATT 回调必须主线程再切页**（Annioo 2026-06-29 实案）

Adjust / `ATTrackingManager` 的 completion 常在 **`com.apple.root.default-qos` 后台 queue** 回调。若在此直接执行 `window.rootViewController = ...`，UIKit 断言 abort（`SIGABRT`），`flutter run` 表现为 `Lost connection` / `getVM: Service connection disposed`。

**Crash 栈特征：**

- `AppDelegate.changeRootViewController` → `-[UIWindow setRootViewController:]`
- 上游 `notifyAttFlowFinished` / `lfWhenAttFlowFinished`
- 常伴随 `UISheetPresentationController` / `UIKeyboardSceneDelegate`（登录页键盘未收）

**修复模板：**

```swift
private static func lfNotifyAttFlowFinished() {
    lfAttFlowFinished = true
    let blocks = lfAttPendingBlocks
    lfAttPendingBlocks.removeAll()
    DispatchQueue.main.async {
        blocks.forEach { $0() }
    }
}

static func lfWhenAttFlowFinished(_ block: @escaping () -> Void) {
    if lfAttFlowFinished {
        DispatchQueue.main.async(execute: block)
        return
    }
    lfAttPendingBlocks.append(block)
}
```

`AppDelegate.changeRootViewController()` 内切 root 前 `window?.endEditing(true)`，且保证主线程：

```swift
func changeRootViewController() {
    let switchRoot = { [weak self] in
        guard let self = self, let flutterVC = self.rootViewController else { return }
        self.window?.endEditing(true)
        self.window?.rootViewController = flutterVC
    }
    if Thread.isMainThread { switchRoot() }
    else { DispatchQueue.main.async(execute: switchRoot) }
}
```

**验收：** 策略成功 → `[ATT] completed` → 切 A 面不 crash；DiagnosticReports 无新 `Runner-*.ips`。

---

## 常见编译报错

### 报错 E：`Value of type 'UInt' has no member 'rawValue'`（Knitio 2026-06-30）

Adjust ObjC 声明：`requestTrackingAuthorizationWithCompletionHandler:(void (^)(NSUInteger status))`  
Swift 桥接后 `completionHandler` 参数类型为 **`UInt`**（已是 authorization status 的 raw 值），**不是** `ATTrackingManager.AuthorizationStatus`。

```swift
// ❌ 编译失败
Adjust.requestTrackingAuthorization(completionHandler: { status in
    print("[ATT] completed status=\(status.rawValue)")
})

// ✅
Adjust.requestTrackingAuthorization(completionHandler: { status in
    print("[ATT] completed status=\(status)")
})
```

**实案**：Knitio `YsArchiveQueryPredicate.ysBindFiberMarkSafelyLk` → commit `55fb094`。

---

## 三栈门控模板（20260706 四包实案）

| 栈 | 项目 | 模式 | Commit |
|----|------|------|--------|
| Pro Swift | Nailoo / Ordiio | `ko_ensureAttRequested` + `ko_whenAttFlowFinished`；策略成功即 ATT；**所有** `changeRoot` / 进 Web / 切 Flutter 包在 `ko_whenAttFlowFinished { … }` 内 | `e467320` / `ff1cf4a` |
| Swift R | Paiooi | `KoAdjustService` 门控；策略成功即 ATT；登录 VC 等 ATT 再切页 | `b7cdb71` |
| OC R | Swaioo | `KoPortalCtrl.m` `ko_initTrackingWithDone:`；Flutter/Web 路由在 ATT 回调内 `changeRoot`；`AppDelegate.m` 主线程 `endEditing` | `9081f1f` |

**勿混用**：Pro Swift 与 Bakioo bootstrap 不同——勿在策略回调里**同步** `changeRoot`，统一走 `ko_whenAttFlowFinished`。

**交叉**：[[2_领域/iOS-Flutter-开发/iOS-KoAst-Swift-pitfalls]] §4 · 会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包B面checklist-20260706]]

---

## 提交信息

```
fix(ios): 解耦 ATT 与 Adjust Token，切页面前等待弹窗

- 策略成功即 requestTrackingAuthorization(completionHandler:)，不再依赖 config aj_token
- 移除 needsRegister 等对 ATT 的 gate
- notifyAttFlowFinished / changeRootViewController 主线程 + endEditing
- Info.plist / Podfile 宏（若本次一并补齐）
```

简版（仅补配置时）：

```
fix(ios): 启用 ATT 权限弹窗

- 恢复 Adjust/原生 requestTrackingAuthorization 调用
- Info.plist 补 NSUserTrackingUsageDescription
- Podfile 补 PERMISSION_TRACKING / PERMISSION_APP_TRACKING_TRANSPARENCY 宏
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
