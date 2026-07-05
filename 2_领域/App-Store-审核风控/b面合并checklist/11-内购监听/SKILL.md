---
name: check-iap-listener
description: >-
  检查合包项目中 A 面内购监听(IAP purchaseStream)是否过早触发，避免抢占 B 面内购业务。
  合并完成后使用。适用于 Flutter(Dart)、Swift、OC 项目。
  当用户提到"内购监听检查"、"IAP 监听"、"purchaseStream"、"补单"、"内购提前触发"时使用。
---

# 内购监听时机检查 (IAP Listener Timing Check)

> **跑完 run 后定位**：Step 10 可能已用 Cursor agent **注入** `>>>>> A面内购监听` marker print。  
> **本 checklist 与 Step 10 的区别**：只读静态分析 + 调用链追踪；**禁止注入/删除 marker**（除非用户明确要求清理 Step 10 注入）。发现问题只报告，不擅自改内购逻辑。

## 背景

A 面和 B 面都有内购功能。内购补单发生在"监听成功"之后。
如果 A 面过早进行内购监听，会把 B 面的内购业务提前处理/结束，导致 B 面出现问题。

**合并完成且 run Step 0–10 跑完后必须执行本检查。**

**与 Step 10 分工：**

| | Step 10 | 本 checklist #11 |
|---|---------|------------------|
| A 面 Dart | agent 分析 + 可能注入 marker | 静态追踪 + 可选读 marker 位置验证 |
| B 面原生 | WARN 扫描，不降级 | 列出注册点 + 时机，A/B 互斥判定 |
| 改代码 | 可能注入 print | **禁止**（除 verify 空提交） |

---

## 检查流程

### Step 1: 定位所有内购监听点（A 面 + B 面）

搜索范围覆盖整个项目，包括：
- A 面代码（Flutter `lib/` 目录）
- A 面 Dart 入口文件（`main.dart`、App 根 Widget）
- B 面代码（iOS 原生 `ios/Runner/` 目录）
- AppDelegate 和 Actor 注册表

#### Flutter (Dart) — A 面

**⚠️ 重点检查：A 面 Dart 入口是否注册了内购监听**

> **历史教训：** 曾出现过 A 面在 `main.dart` 中既做了内购初始化又注册了监听的情况。
> 内购初始化（如 `InAppPurchase.instance.isAvailable()`）是允许的，
> 但在入口处注册监听（`purchaseStream.listen`）是**绝对不允许的**——
> 因为 Dart `main.dart` 在 AppDelegate 启动阶段就已经执行，
> 此时用户还在登录页/Start 页，如果 A 面监听已经注册，就会抢占 B 面的内购事件。

**必须区分"初始化"和"监听注册"：**

| 操作 | 在 main.dart / 根Widget 中 | 判定 |
|------|---------------------------|------|
| `InAppPurchase.instance.isAvailable()` | ✅ 允许 | 仅查询商店可用性 |
| `InAppPurchase.instance` 赋值/保存引用 | ✅ 允许 | 仅初始化实例 |
| `purchaseStream.listen(...)` | ❌ **禁止** | 注册了监听，会抢占事件 |
| `purchaseUpdatedListener.listen(...)` | ❌ **禁止** | 同上 |

**检查步骤（必须追踪完整调用链）：**

1. 读取 `main.dart`，确认 `main()` 函数和 `runApp()` 中调用的每个方法
2. **对 main() 中调用的每个方法，递归追踪其内部实现**，直到确认末端没有 `purchaseStream.listen` 或类似监听注册
3. 读取 App 根 Widget（通常是 `MaterialApp` / `CupertinoApp` 所在文件），确认其 `initState`、构造函数、以及其中调用的方法链末端是否有监听注册
4. 如果根 Widget 使用了全局 Provider/Bloc/GetX 等状态管理，追踪其初始化链路，检查是否在末端某处注册了监听
5. 如果发现初始化和监听混在一起，必须明确指出：初始化可以保留，但监听必须移到具体页面中

**⚠️ 调用链追踪规则（重要）：**

不能只看 `main.dart` 表面是否有 `listen` 关键词。必须追踪每个被调用方法的完整实现。

示例：
```dart
// main.dart 表面看起来很干净
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await IapService.initialize();  // ← 看起来只是初始化？
  runApp(const MyApp());
}
```
```dart
// 但追踪进去发现末端注册了监听！
class IapService {
  static Future<void> initialize() async {
    _instance = InAppPurchase.instance;
    await _instance.isAvailable();        // 初始化 ← OK
    _setupPurchaseListener();              // ← 继续追踪
  }

  static void _setupPurchaseListener() {
    _instance.purchaseStream.listen(       // ❌ 末端注册了监听！
      _handlePurchase,
    );
  }
}
```

**追踪方法：**
1. 在 `main.dart` 中找到所有被调用的方法/函数
2. 对每个方法，全局搜索 `purchaseStream.listen` 和 `purchaseUpdatedListener.listen`
3. 确认这些监听注册是否存在于从 `main()` 可达的调用链上
4. 如果方法涉及异步初始化（`Future<void> init()`），也必须追踪——异步不代表延迟到用户操作后才执行

**主搜索关键词（优先级从高到低）：**

1. `.purchaseStream.listen` ← **最危险，main 中出现即判定风险**
2. `.purchaseUpdatedListener.listen`

**备选特征点（主关键词未命中时使用）：**

1. `final PurchaseDetails purchaseDetails in purchaseDetailsList`
2. `Stream<List<PurchaseDetails>>`

**Dart 入口风险写法示例：**

```dart
// ❌ 严重风险：在 main() 中初始化的同时注册了监听
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  // 初始化 ← 这个没问题
  final iap = InAppPurchase.instance;
  await iap.isAvailable();
  // 监听注册 ← 这个有问题！Dart main 在 AppDelegate 阶段就执行了
  iap.purchaseStream.listen(handlePurchase);
  runApp(const MyApp());
}
```

```dart
// ❌ 风险：在 App 根 Widget 中注册监听
class MyApp extends StatefulWidget { ... }
class _MyAppState extends State<MyApp> {
  @override
  void initState() {
    super.initState();
    // 看起来像是"A面启动后才执行"，但实际上 Flutter 引擎注册后就执行了
    InAppPurchase.instance.purchaseStream.listen(handlePurchase);
  }
}
```

```dart
// ✅ 安全：main.dart 中仅做初始化，不注册监听
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await InAppPurchase.instance.isAvailable(); // 仅初始化，OK
  runApp(const MyApp());
}
// 监听在具体商店页面注册，页面 dispose 时取消
```

#### Swift — B 面 / 原生层

**主搜索关键词：**

1. `SKPaymentQueue.default().add(self)` / `.add(observer)`
2. `paymentQueue(_:updatedTransactions:)`
3. `Transaction.updates` (StoreKit 2)
4. `.updates.makeAsyncIterator()`

**备选特征点：**

1. `SKPaymentTransactionObserver`
2. `func paymentQueue`
3. `Transaction.all`

#### Objective-C — B 面 / 原生层

**主搜索关键词：**

1. `[[SKPaymentQueue defaultQueue] addTransactionObserver:`
2. `- (void)paymentQueue:(SKPaymentQueue *)queue updatedTransactions:`
3. `addTransactionObserver:self`

**备选特征点：**

1. `<SKPaymentTransactionObserver>`
2. `SKPaymentTransaction`

---

### Step 2: 记录所有监听点

找到所有监听后，列出：
- 文件路径
- 行号
- 监听注册的位置（哪个类/方法/生命周期中）
- 该监听何时被触发（App 启动时？页面打开时？用户操作后？）
- 属于 A 面还是 B 面

**关键判断：监听注册的时机**

| 注册时机 | 风险评估 |
|---------|---------|
| App 启动（main/AppDelegate/runApp） | ⚠️ 高风险 — 可能在进入 B 面时已激活 |
| A 面首页/主页 init | ⚠️ 中风险 — 需确认是否在 B 面路由前就初始化 |
| A 面商店页面打开时 | ✅ 低风险 — 通常只在用户主动进入 A 面商店时触发 |
| 用户发起购买操作时 | ✅ 无风险 |

---

### Step 3: 判定规则

以下条件必须同时满足：

1. **在 Start 页面时** — A 面监听断点**不能**触发
2. **进入 A 面后** — A 面监听断点触发是**正常**的（部分监听在商店页面才触发也正常）
3. **进入 B 面后** — A 面监听断点**不能**触发

#### 互斥用户场景特殊规则

当 A/B 面用户互斥（审核用户只进 A 面，普通用户只进 B 面，不会交叉进入）时：

- **B 面监听在 App 启动时注册，但审核用户进入 A 面后不会再进 B 面** → 虽然 B 面监听会被触发，但不影响 A 面业务功能正常运作，判定为 **✅ 安全（可接受）**
- **A 面监听在 App 启动时注册，普通用户进入 B 面后不会再进 A 面** → A 面监听可能抢占 B 面业务，判定为 **❌ 存在风险**

**原因：** A 面购买到账依赖 A 面自己的监听回调完成，B 面监听虽然也会收到事件通知，但只是多跑了一次验单请求，不会阻断 A 面的正常流程。反之，如果 A 面监听提前注册并处理了事件，可能会导致 B 面收不到事件或事件已被 finish。

---

### Step 4: 静态分析判定（AI 可自动完成）

AI 应分析监听注册的调用链，判断：

1. 该监听是否在 App 全局生命周期中注册（如 `initState` of root widget、`AppDelegate didFinishLaunching`）
2. 该监听的注册是否依赖路由/页面跳转条件
3. 该监听注册后是否有对应的 `cancel` / `removeObserver` / `dispose`
4. A/B 面用户是否互斥（审核用户 vs 普通用户）

**自动判定结论模板：**

```
## 内购监听检查结果

### 监听点 #{N}: {文件路径}:{行号}
- 归属: {A面 / B面}
- 注册位置: {类名}.{方法名}
- 注册时机: {App启动 / 页面打开 / 用户操作}
- 风险等级: {高/中/低/无}
- 是否有取消逻辑: {是/否}
- 判定: {✅ 安全 / ⚠️ 需确认 / ❌ 存在风险}
- 原因: {具体说明}
```

---

### Step 5: 输出全景流程图

检查完成后，**必须首先输出一张 Mermaid 全景流程图**，让用户一眼看清内购监听的全貌。

图形输出规范详见下方「完整输出格式要求 → Part 1」。

---

### Step 6: 处理结论

| 判定结果 | 下一步 |
|---------|--------|
| ✅ 所有监听点安全 | 通过，无需额外操作 |
| ✅ 安全（可接受） | B面监听虽被触发但不影响A面功能（互斥用户场景），通过 |
| ⚠️ 存在需确认项 | 建议通过 Debug 运行验证（见手动验证流程） |
| ❌ 存在明确风险 | 联系 @黄荣勇 定位问题，协助处理 |

---

## 手动验证流程（Debug 断点法）

当静态分析无法确定时，需手动验证：

1. 在 Step 1 找到的每个监听点打上断点
2. Debug 运行项目
3. 按以下顺序验证断点触发情况：
   - 停留在 Start 页面 → A 面监听断点**不应触发**
   - 进入 A 面 → A 面监听断点**应触发**（商店页面才触发也正常）
   - 切换身份进入 B 面 → A 面监听断点**不应触发**
4. 若与预期不符 → 联系 @黄荣勇

---

## 完整输出格式要求

检查完成后，输出内容必须包含以下两部分：

### Part 1: 全景流程图（必须首先输出）

用 Mermaid flowchart 一张图展示完整的程序启动 → 路由 → 监听注册 → 购买事件派发全貌。
用户通过这张图就能直观看到所有内购监听在什么时机注册、属于谁、是否有风险。

**图中必须包含的节点：**
- 程序入口（AppDelegate）
- Actor/Manager 注册（如有）
- Start/登录页面
- A 面入口及路由条件
- **A 面 Dart 入口（main.dart → App 根 Widget）— 标注是否干净**
- B 面入口及路由条件
- A 面内购监听注册点（标注时机）
- B 面内购监听注册点（标注时机）
- 购买事件 StoreKit 派发路径
- 各回调被触发的情况和结果

**示例结构（必须按真实程序启动顺序排列）：**

```mermaid
flowchart TD
    subgraph 启动阶段["⚙️ AppDelegate.didFinishLaunching 内按顺序执行"]
        direction TB
        AppEntry["📱 App 启动"]
        FlutterReg["1️⃣ Flutter引擎注册<br/>GeneratedPluginRegistrant.register"]
        DartMain["2️⃣ Dart入口执行<br/>main.dart → runApp() → App根Widget<br/>⚠️ 重点：初始化允许，监听注册禁止"]
        ActorReg["3️⃣ 注册 Actor/Manager<br/>hydrateCompanionRailData()"]
        BListenerReg["🔔 B面监听注册<br/>SKPaymentQueue.default().add(self)<br/>⏰ 此时已注册"]
        SetRoot["4️⃣ 设置rootViewController<br/>→ 登录页"]
        AppEntry --> FlutterReg --> DartMain --> ActorReg --> BListenerReg --> SetRoot
    end

    subgraph 登录页面["📋 登录页"]
        LoginPage["Start/登录页<br/>(原生ViewController)"]
        SetRoot --> LoginPage
    end

    subgraph A面路径["🅰️ A面路径（审核用户）"]
        AEntry["进入 A 面<br/>changeRootViewController()<br/>→ 切换到FlutterViewController"]
        AMain["A面主页<br/>(Flutter已在步骤2️⃣启动)"]
        AStore["A面商店页面"]
        AListenerReg["🔔 A面监听注册<br/>purchaseStream.listen<br/>⏰ 打开商店页面时"]
        ADispose["♻️ A面监听取消<br/>dispose() → cancel()"]
        AEntry --> AMain --> AStore --> AListenerReg
        AStore -->|退出页面| ADispose
    end

    subgraph B面路径["🅱️ B面路径（普通用户）"]
        BEntry["进入 B 面<br/>原生WebView主页面"]
        BPage["B面业务页面"]
        BEntry --> BPage
    end

    LoginPage -->|"审核用户"| AEntry
    LoginPage -->|"普通用户"| BEntry

    subgraph 购买场景["💰 A面购买场景"]
        APurchase["用户在A面购买"]
        StoreKit["🍎 StoreKit 事件派发"]
        ACallback["✅ A面回调<br/>正常到账"]
        BCallback["⚠️ B面回调<br/>多余验单（无影响）"]
        AListenerReg --> APurchase --> StoreKit
        StoreKit --> ACallback
        StoreKit -.->|"B面监听始终活跃<br/>但A/B用户互斥"| BCallback
    end

    style DartMain fill:#e3f2fd,stroke:#1976d2
    style BListenerReg fill:#fff3cd,stroke:#ffc107
    style AListenerReg fill:#d4edda,stroke:#28a745
    style ACallback fill:#d4edda,stroke:#28a745
    style BCallback fill:#fff3cd,stroke:#ffc107
    style ADispose fill:#d4edda,stroke:#28a745
```

**关键：流程图必须反映真实的程序启动顺序。** 以 Flutter 合包项目为例，典型顺序为：
1. AppDelegate 启动
2. Flutter 引擎注册 → Dart `main.dart` 执行（此时 Flutter 侧代码已运行）
3. 原生 Actor/Manager 初始化（B 面监听在此注册）
4. 设置 rootViewController 为登录页
5. 用户登录后路由到 A 面或 B 面

**不同项目的顺序可能不同**，AI 必须阅读 AppDelegate 源码确认实际执行顺序后再画图，不能假设固定顺序。

### Part 2: 监听点详情 + 结论表格

在流程图下方，输出每个监听点的详细信息（文件路径、行号、关键代码片段）和最终结论表格。

**详情格式：**

```
### 监听点 #{N}: {文件路径}:{行号}
- 归属: {A面 / B面}
- 注册位置: {类名}.{方法名}
- 注册时机: {App启动 / 页面打开 / 用户操作}
- 调用链: {完整调用路径}
- 风险等级: {高/中/低/无}
- 是否有取消逻辑: {是/否}
- 判定: {✅ 安全 / ✅ 可接受 / ⚠️ 需确认 / ❌ 存在风险}
- 关键代码: (贴出注册处 3-5 行代码)
```

**结论表格格式：**

```
| 检查项 | 结果 | 说明 |
|--------|------|------|
| A面Dart入口(main.dart/根Widget)是否注册了监听 | ✅ 无监听 / ❌ 有监听 | 初始化允许，listen禁止 |
| A面监听是否在Start页面触发 | ✅/❌ | ... |
| A面监听是否在B面触发 | ✅/❌ | ... |
| B面监听是否影响A面业务 | ✅/❌ | ... |
| A/B用户是否互斥 | ✅/❌ | ... |
| 最终判定 | ✅/⚠️/❌ | ... |
```

---

## 常见问题模式

### Flutter 常见风险写法

```dart
// ❌ 风险：在 App 级别 Widget 的 initState 中直接监听
class MyApp extends StatefulWidget { ... }
class _MyAppState extends State<MyApp> {
  @override
  void initState() {
    super.initState();
    InAppPurchase.instance.purchaseStream.listen((purchases) { ... });
  }
}
```

```dart
// ✅ 安全：在 A 面特定页面中监听，且有 dispose
class AStorePageState extends State<AStorePage> {
  late StreamSubscription<List<PurchaseDetails>> _subscription;

  @override
  void initState() {
    super.initState();
    _subscription = InAppPurchase.instance.purchaseStream.listen((purchases) { ... });
  }

  @override
  void dispose() {
    _subscription.cancel();
    super.dispose();
  }
}
```

### Swift 常见风险写法

```swift
// ❌ 风险：在 AppDelegate 中注册观察者
func application(_ application: UIApplication, didFinishLaunchingWithOptions ...) -> Bool {
    SKPaymentQueue.default().add(self)
    return true
}
```

```swift
// ✅ 安全：在 A 面特定 VC 中注册，viewWillDisappear 时移除
override func viewDidAppear(_ animated: Bool) {
    super.viewDidAppear(animated)
    SKPaymentQueue.default().add(self)
}
override func viewWillDisappear(_ animated: Bool) {
    super.viewWillDisappear(animated)
    SKPaymentQueue.default().remove(self)
}
```

### OC 常见风险写法

```objc
// ❌ 风险：在 AppDelegate 中添加观察者
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions {
    [[SKPaymentQueue defaultQueue] addTransactionObserver:self];
    return YES;
}
```

```objc
// ✅ 安全：在 A 面特定 VC 中添加，dealloc 时移除
- (void)viewDidAppear:(BOOL)animated {
    [super viewDidAppear:animated];
    [[SKPaymentQueue defaultQueue] addTransactionObserver:self];
}
- (void)dealloc {
    [[SKPaymentQueue defaultQueue] removeTransactionObserver:self];
}
```

---

## 检查后操作

### 情况一：检查通过（最终判定为 ✅）

自动执行空 commit（`--allow-empty`），标记内购监听检查已通过。这样后续人员看到此 commit 就知道该步骤已完成，无需重复检查。

```bash
git commit --allow-empty -m "verify(iap): 内购监听检查通过 ✅

检查结论:
- A面Dart入口(main.dart/根Widget)无监听注册
- A面监听仅在商店页面打开时注册，dispose时取消
- B面监听不影响A面业务（A/B用户互斥）
- 无提前触发风险"

git push
```

commit message 中必须包含：
- 使用 `verify(iap):` 前缀
- 列出关键检查结论（哪些项通过了）
- 如果是"安全（可接受）"的情况，说明原因（如"A/B用户互斥"）

**使用 `--allow-empty` 是因为检查过程是只读的，不会修改任何文件，但需要在 git 历史中留下记录。**
**必须 `git push` 到远程**，确保团队成员都能看到检查已完成。

### 情况二：检查发现问题（最终判定为 ⚠️ 或 ❌）

**不执行 git commit。** 向用户报告问题并提供处理建议：

```
## ❌ 内购监听检查未通过

### 问题描述
{具体描述发现了什么问题}

### 问题位置
- 文件: {文件路径}
- 行号: {行号}
- 代码: {问题代码片段}

### 建议处理方式
{给出具体修改建议，如"将 purchaseStream.listen 从 main.dart 移到商店页面的 initState 中"}

### 需要手动处理
请 @黄荣勇 或负责人确认并修复后，重新运行内购监听检查。
```

**严禁 AI 自行修改内购相关代码**——内购业务逻辑复杂，自动修改可能引入新问题，必须由负责人手动处理。

---

## 注意事项

- 一个项目中可能有**多个**监听点，必须全部找出并逐一检查
- 不要遗漏第三方 IAP 封装库内部的监听注册（如 `flutter_inapp_purchase`、`purchases_flutter` 等）
- 对于使用 RevenueCat 等第三方 SDK 的项目，搜索其初始化方法（如 `Purchases.configure`）
- B 面代码通常在 `ios/Runner/` 目录下，不要只搜索 Flutter `lib/` 目录
- 程序真正的首页是 iOS 原生的登录页（通过 AppDelegate 设置 rootViewController），不是 Flutter 的 main.dart
- 检查通过后才能 git commit，有问题时交给人工处理
- **`_original_a_side` 文件夹必须忽略** — 这是旧的 A 面代码备份，不参与检查。只检查另一个与包名同名的文件夹（如 `Cetra/Cetra/`），那才是合并后的正确代码

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
