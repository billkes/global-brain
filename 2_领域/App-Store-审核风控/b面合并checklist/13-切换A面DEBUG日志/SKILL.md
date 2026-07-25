---
name: a-side-switch-debug-log
description: >-
  在万法归一合包后的 Flutter iOS 项目 AppDelegate.changeRootViewController() 中，
  补回 B 面模板的 DEBUG 三行日志（进入A面了id=...），且不得删除原有 userId print；
  并确保 Runner target 的 Debug 配置启用 DEBUG 编译条件（Active Compilation Conditions）。
  适用于 A 面 Flutter + B 面 Web/Swift 合包项目，含 KoAst 混淆/字符串加密后的代码。
  当用户提到「切换A面日志」「changeRootViewController DEBUG」「进入A面了id」
  「AppDelegate 加三行」「Active Compilation Conditions」「B 面合包 checklist」
  「no member measureqiCardBound」「Step7 覆盖 AppDelegate」「DEBUG 日志不打印」时使用。
---

# 13 切换 A 面 DEBUG 日志补全

> 路径约定见主 `SKILL.md`。本文 `<项目>` 占位等同主索引的 `<合并>`。  
> **跑完 run 后定位**：Step 6 可能已设 `SWIFT_ACTIVE_COMPILATION_CONDITIONS`；**不保证**切 A 面日志存在——KoAst 后切 A 面常在 **B 面 VC**，不在 AppDelegate。

## 背景

B 面 OC 模板在 `changeRootViewController` 的 userId 打印处有 **3 行**：

```objc
#ifdef DEBUG
    NSLog(@"进入A面了id=%@", [[KoApp shared] ko_userId]);
#endif
```

合包到 A 面 Swift `AppDelegate.swift` 后，通常只剩一行 `print("id" + ...)`，需**在其后追加** Swift 等价三行，**不能删除原行**。

**OC 与 Swift 预处理写法：**

| 语言 | 写法 |
|------|------|
| OC（B 面 `.m`） | `#ifdef DEBUG` … `#endif` |
| Swift（A 面 `AppDelegate.swift`） | `#if DEBUG` … `#endif` |

二者都依赖 **Debug 构建配置里定义 `DEBUG` 宏/编译条件**，否则 `#if DEBUG` / `#ifdef DEBUG` 块不会生效。

---

## 1. 配置 Runner Debug 编译条件（必做，与代码同等重要）

代码里写了 `#if DEBUG` 仍不够：必须在 Xcode 工程为 **Runner target** 的 **Debug** 配置定义 `DEBUG` 编译条件，否则 Swift 预处理不会进入 DEBUG 块。

**常见漏配现象：** Build Settings → **Swift Compiler - Custom Flags** → **Active Compilation Conditions** → 选中 **Runner** target 后，**Debug 行为空**（Profile / Release 也应为空）。仅 RunnerTests 有 `DEBUG` 不算通过。

### Xcode 操作

1. 打开 `<项目>/ios/Runner.xcworkspace`（或 `.xcodeproj`）
2. 左侧选中 **Runner** target（带 App 图标的那个，**不是** RunnerTests）
3. **Build Settings** → 搜索 **Active Compilation Conditions**（中文界面可能在「Swift 编译器 - 自定义标记」下）
4. 展开 **Active Compilation Conditions**，在 **Runner** 列的 **Debug** 行填入：`DEBUG`
5. **Profile / Release** 行保持为空（勿填 `DEBUG`）

### 文件级修改（Agent 必用，直接改 pbxproj）

**不要**只改 RunnerTests；**必须**改 **Runner target** 的 Debug `XCBuildConfiguration`。

#### Step 1：检测 Runner 是否已配置

```bash
PBX="<项目>/ios/Runner.xcodeproj/project.pbxproj"

# 列出所有 SWIFT_ACTIVE_COMPILATION_CONDITIONS 出现位置
rg -n 'SWIFT_ACTIVE_COMPILATION_CONDITIONS' "$PBX"

# 定位 Runner target 的 Debug 块（特征：含 Runner/<A面名>/Core 的 LIBRARY_SEARCH_PATHS）
rg -n 'Runner/.*/Core' "$PBX" -A 30 | rg -n 'name = Debug'
```

若 `SWIFT_ACTIVE_COMPILATION_CONDITIONS` 只出现在 `TEST_HOST` / `BUNDLE_LOADER` 附近 → 那是 **RunnerTests**，不算通过。

#### Step 2：定位 Runner Debug 配置块

在 `project.pbxproj` 中搜索 **Runner target** Debug 块，识别特征（以 Floroo 为例）：

```
LIBRARY_SEARCH_PATHS = (
    "$(SRCROOT)/Runner/Floroo/Core",
    "$(SRCROOT)/Runner",
);
...
name = Debug;
```

该 `buildSettings = { ... }` 块就是 **Runner target · Debug**，不是项目级 Debug（项目级无 `LIBRARY_SEARCH_PATHS` 指向 `Runner/<A面名>/Core`）。

Flutter 工程 Runner Debug 块 ID 多为 `97C147061CF9000F007C117D /* Debug */`，但以 **LIBRARY_SEARCH_PATHS 含 Runner/<A面名>/Core** 为准，不硬编码 ID。

#### Step 3：插入编译条件

在 Runner Debug 块的 `buildSettings` 内、`SWIFT_OBJC_BRIDGING_HEADER` **之前**加入一行：

```
SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG;
```

**修改前（缺配置）：**

```
SWIFT_OBJC_BRIDGING_HEADER = "Runner/Runner-Bridging-Header.h";
SWIFT_OPTIMIZATION_LEVEL = "-Onone";
```

**修改后：**

```
SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG;
SWIFT_OBJC_BRIDGING_HEADER = "Runner/Runner-Bridging-Header.h";
SWIFT_OPTIMIZATION_LEVEL = "-Onone";
```

**禁止：**
- 在 Profile / Release 的 Runner 块加 `DEBUG`
- 只改 RunnerTests 的 Debug 块
- 改项目级 `97C147031CF9000F007C117D /* Debug */`（那是 Project，不是 Runner target）

#### Step 4：验证

```bash
# Runner Debug 块内应有 DEBUG（配合 LIBRARY_SEARCH_PATHS 人工确认是同一块）
rg -B 20 'SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG' "$PBX" | rg 'Runner/.*/Core'

# 全文件至少 2 处 DEBUG 也正常（Runner + RunnerTests 各一）
rg -c 'SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG' "$PBX"
```

期望：含 `Runner/<A面名>/Core` 的 Debug 块中出现 `SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG;`。

**注意：**

- 改 **Runner** target 的 Debug 配置，不要只改 RunnerTests。
- Flutter 新建工程通常已有该配置；合包/迁移后可能丢失，需补回。
- 项目级 Debug 通常还有 `GCC_PREPROCESSOR_DEFINITIONS = DEBUG=1`（供 OC `#ifdef DEBUG`）；Swift 侧以 `SWIFT_ACTIVE_COMPILATION_CONDITIONS` 为准。

---

## 2. 修改切 A 面代码

1. **定位切 A 面方法**（按优先级；**含 OC `.m`**）：
   ```bash
   rg -n '进入A面了id|changeRootViewController|SwitchToFlutter|switchToFlutter' \
      <项目>/ios/Runner --glob '*.{swift,m,h}'
   rg -n 'rootViewController\s*=\s*.*[Ff]lutter|rootViewController' \
      <项目>/ios/Runner --glob '*.{swift,m}' | head -30
   ```
   | 形态 | 说明 |
   |------|------|
   | `AppDelegate.m` 内 `#ifdef DEBUG` + `进入A面了id=` | ✅ Treloo 等 OC 合包 |
   | B 面 VC 内 `*SwitchToFlutter*` + `#if DEBUG` | ✅ Knitio 实案（非 AppDelegate） |
   | 仅有 `print("id"` 无 `进入A面了id` | ❌ 需补 DEBUG 三行 |
   | 完全找不到切 Flutter 方法 | ❌ 沿 #10 策略成功分支人工追 `changeRoot` |

   KoAst 混淆后常**不在** `AppDelegate`。找到已有 userId 打印 + 切 `FlutterViewController` / `rootViewController` 的方法即可。
2. 方法内结构应为：

```swift
func changeRootViewController() {
    let switchRoot = { [weak self] in
        guard let self = self else { return }
        print("id" + (...原有 userId 读取...))   // 保留，勿删
        #if DEBUG
        print("进入A面了id=\((...混淆 key 读取 userId...))")
        #endif
        guard let flutterVC = self.rootViewController else { return }
        self.window?.endEditing(true)             // 与 #10 ATT 切页同路径时避免键盘冲突
        self.window?.rootViewController = flutterVC
    }
    if Thread.isMainThread { switchRoot() }
    else { DispatchQueue.main.async(execute: switchRoot) }
}
```

> 若 #10 已做 `lfWhenAttFlowFinished` 延迟切页，本方法仍可能被 ATT 后台回调间接触发 — **必须主线程**（见 `10-ATT权限弹窗/SKILL.md` §6）。

---

## 查找混淆后的 userId key

原行通常用字面量 `"userId"`，混淆后存储 key 不同，DEBUG 行必须用**项目内实际读写 userId 的 key**。

**步骤：**

1. 在 `ios/` 下搜索注释 `用户 ID`：
   ```bash
   rg '用户 ID' <项目>/ios --glob '*.swift'
   ```
2. 找到 **写入/读取 userId** 的那行（常见为 boot 初始化或 map/set 调用）。
3. 复制该行用于 **读取** 的 key 表达式（不是字典 value 侧）。
4. 将该 key 代入 `print` 中的 getter（与 AppDelegate 原行同一套 API）。

**常见 getter 名称（因项目而异）：**

| getter | 示例项目 |
|--------|----------|
| `bindFlowCoord` | Yovian |
| `formatCoinCostDescriptionText` | Crafto |
| `trackExportUsageLane` | Beautix |
| `trimFolioExcess` | Outvio |
| `sortEeByResortAz` | Skiole |
| `animatePosterTransitionoi` | Famioy |

**已落地参考（只作模式参考，以当前项目 grep 结果为准）：**

```swift
// Yovian
CjgqyVaultArchiveProtocol.draftTitle.bindFlowCoord(CjgqyVaultSortOrder.shared.snapToMonthGroup(61))

// Crafto
EmptyStatePanelView.rotationAngle.formatCoinCostDescriptionText(ChipAppearanceConfiguration.dismissQuotaViolationAlert("hYOVgrmU"))

// Beautix
LldreVoiceTranscodeService.clampedBal.stepCnt.trackExportUsageLane((158.presetChips))

// Outvio
AxxgyAlignPreviewViewController.tileRow.trimFolioExcess("zMrcy/Dd".headerTint)

// Skiole
SekeiEeSavedEntryEntity.sheetEeTop.createdEeMs.sortEeByResortAz(("Cn95b3hDbg==" >> 0xDD))

// Famioy
FoaimoiPackChecklistState.isCollapsedoi.animatePosterTransitionoi(FoaimoiGearDiaryViewController.shared.syncGearCategoryChipsoi(196))

// Brimoo（getter 在 footerTextru；key 用 boot 里 userId 读写侧的混淆表达式，勿猜）
BrruiPhotoruCompressService.footerTextru.startEventFromPackru((148<<<26))

// Knioyy（getter 在 stalequiFlag.bounceqiPunchButton；AppDelegate 可用字面量 "userId"）
QiknkRowqiCounterViewController.stalequiFlag.bounceqiPunchButton("userId")

// Floroo
TrimCadenceDetailView.categoryHx.pillFillHx.formatLifespanValue("userId")

// Budgio
XcbuuBandShelfViewController.xcbuuMarginHorz.xcbuuCalculateRemainingSlots("userId")

// Knitio（切 A 面在 YsWipSnapshotEntity.ysSwitchToFlutterFaceLk，非 AppDelegate）
// uid 与原有 print 同行：ysTitleLenLk?[("ifz67PvA7Q==" ^ 0x5)] as? String
```

**Knitio 实案（2026-06-30）**：混淆后切 A 面在 `YsWipSnapshotEntity.ysPeekSegmentBarIfReadyLk` → `ysSwitchToFlutterFaceLk`；须配合 #10 的 `ysWhenAttFlowFinishedLk` 延迟切 root。Commit `38341dd`。

**铁律：** `print` 里的表达式必须从**当前项目** `rg '用户 ID'` 或现有 `AppDelegate` / boot 读 userId 行**原样复制**，禁止跨项目套用 getter 名或中间属性名。

---

## 常见报错与处理

补三行后 `flutter run` / `xcodebuild` 失败时，按报错对号入座。

### 报错 A：`Value of type 'XXX' has no member 'YYY'`

**典型日志（Knioyy 实案）：**

```
Swift Compiler Error: Value of type 'QiknkWeekqiRailBuilder' has no member 'measureqiCardBound'
... AppDelegate.swift:26:60
```

**原因：** Agent 套用了错误模板——把 **别的类/中间层** 上的 getter 名（如 `measureqiCardBound`）写到了 **当前类型** 上；混淆后 getter 挂在**子对象**（如 `.gridqiCols`、`.pillFillHx`）上，或类名已随 Step9 改名。

**处理：**

1. 在 `<B面代码>` 搜 `用户 ID`，找到**读取** userId 的那一行（不是写入 value 侧）。
2. 整段复制 **接收者链 + getter + key**，仅替换进 `print`：
   ```bash
   rg '用户 ID' <项目>/ios/Runner --glob '*.swift' -B 1
   ```
3. 对照 `AppDelegate` 里 `application` 已用的单例链（如 `QiknkRowqiCounterViewController.stalequiFlag`），userId 读取应走**同一套**存储 API。
4. **禁止**把 `footerqiHeight.measureqiCardBound` 写成根单例方法——若 grep 显示是 `footerqiHeight.gridqiCols.measureqiCardBound(...)`，必须带 `.gridqiCols`。

| 错误写法 | 正确思路 |
|---------|---------|
| `单例.measureqiCardBound("userId")` | 用 grep 到的完整链，如 `单例.gridqiCols.measureqiCardBound((209.playerqiRate))` 或 `单例.xxx.bounceqiPunchButton("userId")` |
| 抄其他项目的 getter 名 | 只抄**本项目** `用户 ID` 注释旁那一行 |

---

### 报错 B：能编译，但控制台没有 `进入A面了id=`

**原因（二选一或兼有）：**

1. Runner target Debug **未**配置 `SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG`（仅 RunnerTests 有）。
2. 三行结构写反：整段包在 `#if DEBUG` 里，或只有 `userid->` 没有 `print("id"+...)`。

**处理：**

1. 按上文 §1 补 Runner Debug 的 `DEBUG` 编译条件。
2. 确认结构为：**Release 也有** `print("id" + ...)`；**仅 Debug 有** `进入A面了id=`（见 §2 模板）。

---

### 报错 C：重跑 Step 7–9 后 #13 被覆盖

**现象：** KoAst / 流水线会改写 `AppDelegate.swift`，恢复为仅 `#if DEBUG` + `userid->`，且 `pbxproj` 里 Runner Debug 的 `DEBUG` 宏丢失。

**处理：** Step 7–9 完成后**再跑一遍 #13**（AppDelegate 三行 + Runner `SWIFT_ACTIVE_COMPILATION_CONDITIONS`），userId 表达式按**新混淆符号**重新 `rg '用户 ID'` 复制，勿沿用旧类名。

### 报错 D：Step 10 自动修正误改 DEBUG 文案（Runioy 2026-07-02）

**现象：** Step 10 把 OC `AppDelegate.m` 里正确的 `进入A面了id=` 改成 `userId:` 格式，#13 初检 ❌。

**处理：** checklist #13 恢复标准文案；**勿假设 Step 10 已做对 #13**。实案：`d0dea4d` → `fc29627`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md` §踩坑 3。

---

### 报错 E：`Cannot find 'KoKernel' in scope`（重跑 Step7 前旧写法残留）

**原因：** AppDelegate 仍引用 Step6 的 `KoKernel.ko_shared`，但 Core 已是混淆后类型。

**处理：** 与 `application` 里 `rootViewController = ...` 同一套入口类/单例，并改用新 getter 读 userId。

---

### 修复后自检

```bash
cd <合并>
flutter build ios --simulator --debug 2>&1 | rg 'error:' || echo "compile ok"
rg 'print\("id"|userid->|进入A面了id' ios/Runner --glob '*.swift'
rg -B 20 'SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG' ios/Runner.xcodeproj/project.pbxproj | rg 'PRODUCT_NAME = "\$\(TARGET_NAME\)"'
```

---

## 约束

1. **必做配置**：Runner Debug 的 Active Compilation Conditions 含 `DEBUG`（见上文 §1）。
2. **只改** `AppDelegate.swift` 的 `changeRootViewController()`（除非该方法不在 AppDelegate）。
3. **保留**原有 `print("id" + ...)`，在其**后面**插入 `#if DEBUG` 块。
4. DEBUG 文案固定为：`进入A面了id=\(...)`（与 B 面模板一致）。
5. Swift 用 `#if DEBUG` / `#endif`；B 面 OC 保留 `#ifdef DEBUG` / `#endif`，不要混用语法。
6. Release/Archive 构建不应包含 DEBUG 行；原 `print` 仍会在 Release 执行（与合包前行为一致）。

---

## 验证

1. **配置**：Runner Debug 存在 `SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG`。
2. **编译**：Xcode Debug 构建通过。
3. **运行**：Scheme → Run → Build Configuration 为 **Debug**（默认）。
4. **触发**：走完 B 面流程，切到 A 面（调用 `changeRootViewController`）。
5. **控制台**应出现两行：
   - `id...`（原行）
   - `进入A面了id=...`（仅 Debug；若缺此行，先查 §1 配置）

检测是否已补全：

```bash
rg 'SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG' <项目>/ios/Runner.xcodeproj/project.pbxproj
rg '#if DEBUG' <项目>/ios/Runner/AppDelegate.swift
rg '进入A面了id' <项目>/ios/Runner/AppDelegate.swift
```

---

## 输出

完成后一句话汇报：**已在 `<项目>` 补全 Runner Debug 编译条件 + AppDelegate DEBUG 三行，userId key 为 `<表达式>`，原 print 已保留。**

提交信息示例：

```
fix(ios): 补全切换 A 面 DEBUG 日志与编译条件

Runner Debug 启用 SWIFT_ACTIVE_COMPILATION_CONDITIONS=DEBUG；
AppDelegate 保留原 userId print，追加 #if DEBUG 进入A面了id 输出。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
