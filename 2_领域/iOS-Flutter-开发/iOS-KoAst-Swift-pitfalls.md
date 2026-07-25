# iOS KoAst / 合包 Swift 踩坑

> KoAst 重组、字符串加密、B 面合包后 Swift 侧通用问题。与 `2_领域/App-Store-审核风控/b面合并checklist/` 互补。

---

## 1. LazyMapSequence 写入 `[String: Any]` 后 `as! [String]` 崩溃

### 现象

```
Could not cast value of type 'Swift.LazyMapSequence<...>' to 'Swift.Array<Swift.String>'
```

常出现在 ATT 回调后继续 B 面 Web 初始化、`applyRidgeMeqed` / `ko_applyWebEval` 等路径。

### 根因

原 B 面方法**返回类型为 `[String]`**，lazy 链在 return 时由编译器隐式物化：

```swift
func ko_webMessageHandlers() -> [String] {
    return raw.components(separatedBy: ",")
        .lazy.map { ... }.filter { ... }.map { $0 }
}
```

KoAst regroup 后改为 **`[String: Any]` 字典存值**，lazy 链作为 `Any` 存入，**不会**自动变成 `[String]`；下游 `dict[key] as! [String]` 运行时失败。

### 修复

在写入字典前显式 `Array(...)`：

```swift
return [(188.twinMeqed): Array(raw
    .components(separatedBy: ",")
    .lazy.map { $0.trimmingCharacters(in: .whitespaces) }
    .filter { !$0.isEmpty }
    .map { $0 }
), ...]
```

或去掉 `.lazy`（小数组无性能差异）。

### 检测

```bash
rg '\.lazy' <B面代码> --glob '*.swift'
# 对每个命中：追踪该表达式是否进入 [String: Any] / Any，再被 as! [String] 消费
rg 'as! \[String\]' <B面代码> --glob '*.swift'
```

### 实案

| 项目 | 文件 | Commit |
|------|------|--------|
| Slidoo | `MeqedTripUnlockMeqedFlowViewController.applyMeqed()` | `8094110` |

---

## 2. `[TEST]` 计数 20（期望 19）：嵌套分支重复标记

### 现象

`rg -c '\[TEST\]' ios/Runner --glob '*.swift' | awk …` 得 **20**，基准 Step 4 为 **19**。

### 常见原因

外层已有完整四行 `// [TEST] … // [PROD] …` 块，**switch / if 分支内又复制一份**同描述标记（如 `包名`、`防截屏`）。

### 修复

保留**一处**四行标记块 + PROD 生效代码；分支内只留业务调用，不再重复 `[TEST]`/`[PROD]` 注释。

### 实案

| 项目 | 位置 | 说明 |
|------|------|------|
| Slidoo | `MeqedWeatherTierMeqedCopyProvider.splitRidgeMeqed` case 1 | 外层 `包名` 块 + case 1 内重复 → 删内层 |
| Quotoo | `FlExportMemoState.flDeselectQuickSealGlyphYk` frame==8 | 外层 `包名` 块 + `bundleId.isEmpty` 内层重复 → 删内层注释 |
| Pureio | `PwkuJournalwkuPromptEntity.readscroTagwku` entity 包名 | 同上：`bundleId.isEmpty` 内又贴 `[TEST]/[PROD]` → 删内层（`670390f`） |
| Nailoo | `KoRE06_2.swift` `bundleId.isEmpty` | 嵌套重复「包名」四行块 → 删内层（`63d82ea`） |
| Ordiio | `KoRE06_2.swift` 同上 | 同上（`7707986`） |
| Swaioo | `KoNetGate.m` | 重复「API: 获取应用配置」`[TEST]/[PROD]` 注释 → 删重复块（`efbe62c`）**⚠️ 过度删除：整段四行块被删光，见 §6** |
| Nibioy | 防截屏双 init | **保留两处 init 标记**；759160b 合并至 `qeBeginExportSession()` 为误修，545570f 已还原（见 `Nibioy-20260629-B面合包索引.md`） |

### 防截屏 ≠ 可合并的重复标记

`KoSecureContainer` / `QeniwQeSuspectItemScanner` 两个 init 各一套 `[TEST]/[PROD]` 是**脚本约定**，不是嵌套重复：

- **TEST**：`print("防截屏关闭")` 占位 + **注释** `ko_setupSecure()` / `qeBeginExportSession()` 调用
- **PROD**：注释 `print` + **执行** setup 调用
- setup 方法体内**不放**环境标记，只保留 `ko_shouldExclude()` 等版本特例

grep `[TEST]` 得 20 行（19 项 + 防截屏多 1 行）时**勿强行合并为 19**。

---

## 关联

- B 面 checklist #12：`2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL.md`
- Slidoo 合包索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Slidoo-20260629-B面合包索引.md`
- Quotoo 合包索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Quotoo-20260629-B面合包索引.md`
- Pureio 合包索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Pureio-20260630-B面合包索引.md`
- Treloo ATT 顺序：`1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260701-B面合包索引.md`
- Petloo ATT 顺序：`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`
- Braoio ATT 顺序（OC `beginSplashAssetPreloadEpy:done:`）：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md`
- Runioy ATT 顺序（OC `faponToggleCheckpointCell:done:`）：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md`
- Inkloo ATT 顺序（OC `uyObtainWelcomeScreenPj:done:`）：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-B面合包索引.md`
- WanFaGuiYi 流水线分工：`2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md`

---

## 3. AppDelegate 残留 `ko_v0` 字典键（#9 敏感字符）

KoAst 后 B 面启动 VC 工厂返回混淆键（如 `("VD87CyJk" + 0x94)`），但 `AppDelegate` 仍写 `["ko_v0"]` → 敏感字扫描命中 + 运行时取错键。

**修复：** `rg 'ko_v0' ios/Runner/AppDelegate.swift`，改为与 `pwkuLiftwkuCautionCell()` / 工厂返回 dict **同一套**键表达式。

**实案：** Pureio `e6b6aab`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Pureio-20260630-B面合包索引.md` §踩坑 2。

---

## 4. OC B 面：ATT 先于 changeRoot（Treloo 2026-07-01）

### 现象

审核包（策略 flag=YES）路径：**先** `changeRootViewController` **再** 调 ATT 入口 → 真机 ATT 不弹或极难看到。

### 根因

登录 VC 路由表 A 面分支（Treloo `VnCompareLookPairCell`）：

```objc
// ❌
changeRootViewController();
vnCountKeywordHitsAr();  // 内部 requestTrackingAuthorization
```

B 面分支若 **同步** 切 Web 而不等 ATT `done`，同理。

### 修复

ATT 门控带 `done` block → 在 ATT 完成回调（**主线程**）里再切 root / 进 Web。`changeRootViewController` 内 `dispatch_async(main)` + `[window endEditing:YES]`。

### 实案

| 项目 | Commit | 备注 |
|------|--------|------|
| Treloo | `708b9b2` | OC |
| Petloo | `ecccbd8` | OC `ko_initTrackingWithDone:` |
| Braoio | `38ae4c0` | OC |
| Runioy | `8cee4fe` | OC |
| Swaioo | `9081f1f` | OC R，`KoPortalCtrl.m` |
| Nailoo | `e467320` | Pro Swift `ko_ensureAttRequested` / `ko_whenAttFlowFinished` |
| Ordiio | `ff1cf4a` | Pro Swift 同上 |
| Paiooi | `b7cdb71` | Swift R `KoAdjustService` 门控 |

### Pro Swift 门控模板（Nailoo/Ordiio 2026-07-06）

策略成功 → 调 ATT 入口；**所有** `changeRoot` / 进 Web / 切 Flutter 须包在 `ko_whenAttFlowFinished { … }` 内，勿在 ATT 回调外同步切页。

## 5. Flutter Debug 残留 Bonjour（Paiooi 2026-07-06）

`Info.plist` 若含 `NSBonjourServices: _dartVmService._tcp` + `NSLocalNetworkUsageDescription`（Flutter attach 调试用）→ 提审前删除；编辑时勿误删/误改 `NSMicrophoneUsageDescription` 等正式权限键。

**实案：** Paiooi `0850e8f`；会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包B面checklist-20260706]]。

---

## 6. OC NetGate：config 响应 URL 检查的 `[TEST]/[PROD]` 被整段删除（Swaioo 2026-07-08）

### 现象

测试环境接口加密异常：「无法使用正常密钥解密」。oauth 请求 `encryptKey` 为空，密文用 32×`'0'` 可本地解密。

### 根因

`efbe62c fix(ios): 恢复环境切换标记` 在 `KoNetGate.m` 响应处理器里**删掉了 config URL 检查的四行 `[TEST]/[PROD]` 块**（本意删「重复」注释，实际只留 PROD 路径 `containsString`）。

测试环境 config URL 为 `/config/getAppConfigPostV2`，PROD 为 `/setting/res/syncdata_min_table/get`。标记缺失 → `switch_env` 无法切换该检查 → `resolveConfigData` 不触发 → `ko_cipherKey` 空 → oauth 空 key 加密。

**Step 6–9 无回归**；运行时 log 已验证修复后 oauth `key=75e2b9a2...`，`decrypt=OK`。

### 修复

补回四行块（TEST if 注释 + PROD if 生效 + 共用 `resolveConfigData` body），再 `switch_env test`。

```objc
// [TEST] API: 获取应用配置
// if ([urlStr containsString:TEST_PATH]) {
// [PROD] API: 获取应用配置
if ([urlStr containsString:PROD_PATH]) {
    [self ko_resolveConfigData:reply.ko_data];
}
```

### 检测

```bash
rg "resolveConfigData|swuvaTrimuvCalendarGap" ios/Runner --glob '*.m' -A5
# 确认 code==0 分支内存在 [TEST]/[PROD] 四行块，且 TEST/PROD 路径与 Step 4 api 映射一致
rg -c '\[TEST\]' ios/Runner/Swaioo/Queue/*NetGate* ios/Runner/Swaioo/Queue/*StepuvCounter*
```

### 实案

| 项目 | 文件 | Commit |
|------|------|--------|
| Swaioo | `SwuvaStepuvCounterView.m`（原 `KoNetGate.m`） | 误删 `efbe62c`；修复 `faf13c9` |

会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-oauth-empty-key-fix-20260708]]。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
