---
name: restore-switch-env-markers
description: >-
  B 面合包 check 第 12 步：检测并修复 KoAst 代码重组后丢失的 [TEST]/[PROD] 环境切换标记块，确保 switch_env.sh 可正常切换测试/正式环境。
  适用于万法归一合包后的 iOS Swift 项目（含字符串加密混淆后的代码，标记块分布在 <B面代码> 多个文件中，并非固定在 KoData.swift）。
  当用户提到「环境切换标记」「switch_env」「TEST/PROD 标签丢失」「ko-ast-transform 后无法切环境」时使用。
---

# 12 环境切换标记检测与修复

> 路径约定见主 `SKILL.md`。混淆后标记块**散落**在 `<B面代码>` 各文件中。  
> **跑完 run 后定位**：Step 7–9 可能打乱/加密，但 `[TEST]/[PROD]` **注释通常保留**（`run.sh` 菜单 [11] switch_env 依赖）。本步与 switch_env **互补**：那边切环境，这边验标记完整。

## 背景

`switch_env.sh` 依赖每个配置项的 **4 行标记块**：

```swift
// [TEST] 描述
// 测试环境代码（被注释）
// [PROD] 描述
正式环境代码（生效）
```

历史应有 **19 个** `[TEST]` 标记（**19 项配置**），覆盖：

| 类别 | `[TEST]` 描述关键词（应有 1 条） |
|------|----------------------------------|
| API ×7 | `获取应用配置` `获取策略配置` `安全认证授权` `创建充值订单` `IAP支付充值` `归因记录上报` + 重复应用配置（部分包在第二文件） |
| URL ×4 | `H5 Domain` `App Domain` `IM Domain` `Log Domain` |
| 链接/Token ×6 | `Privacy Policy` `Terms of Use` `包名` `AppID` `AJ App Token` `AJ Purchase Token` |
| AJ 环境 ×1 | `AJ 归因环境` |
| 防截屏 ×1 | `防截屏` |

> 不同 B 面模板描述字面略有差异；以 **Step 4 基线 commit 的 `[TEST]` 描述集合** 为准，当前树应 **描述项齐全**，计数允许 **19 或 20**（防截屏双 init）。

## 检测

### Step 1: 找基线 commit

找「Step 4: 包信息替换」commit 作为基准（基准的 [TEST] 数量是 19）：

```bash
cd <合并>
git log --oneline | rg "Step 4|包信息替换"
```

### Step 2: 对比数量

```bash
git grep -c '\[TEST\]' <基准commit> -- '*.{swift,m,h}' | awk -F: '{s+=$2} END{print s}'   # 历史
rg -c '\[TEST\]' ios/Runner --glob '*.{swift,m,h}' --glob '!_original_a_side/**' | awk -F: '{s+=$2} END{print s}'   # 当前
rg '\[TEST\]' ios/Runner --glob '*.{swift,m,h}' --glob '!_original_a_side/**' | sed 's/.*\[TEST\] //' | sort -u   # 描述清单
```

期望两者均为 **19**。若当前 < 19 → ❌；若当前 **> 19** → ⚠️/❌（常见重复项，见下）。

**KoAst 后 git 基线可能为 0**：`Step 4: 包信息替换` commit 上往往尚无 `[TEST]` 行（标记在后续混淆/加密才写入）。此时**勿死磕** `git grep` 差集，以当前 `ios/Runner` 计数 **=19** 与描述项齐全为准（Nibioy 2026-06-29 实案）。

**计数 >19 常见原因**：
- **防截屏双 init 是正确结构**（Nibioy 2026-06-30 实案纠正）：`KoSecureContainer` / `QeniwQeSuspectItemScanner` 在 `init(frame:)` 与 `init(coder:)` **各贴一套** `[TEST]/[PROD]`，grep 得 **20 行 `[TEST]`** 但逻辑仍算 **1 项配置**。**禁止**把标记合并进 `ko_setupSecure()` / `qeBeginExportSession()` 方法体——否则 init 无条件调用 setup，测试包仍会启用防截屏。
- **嵌套 switch/if 重复同一描述**（Slidoo 2026-06-29：`splitRidgeMeqed` 外层已有 `包名` 四行块，case 1 内又复制 → 删内层注释；Quotoo 2026-06-29：`FlExportMemoState` frame==8 外层 `包名` 块 + `bundleId.isEmpty` 内层又贴一套 → 删内层 `[TEST]/[PROD]` 注释）。详见 `2_领域/iOS-Flutter-开发/iOS-KoAst-Swift-pitfalls.md` §2。

### Step 3: 找缺失项

```bash
comm -23 \
  <(git grep '\[TEST\]' <基准commit> -- '*.swift' | sed 's/.*\[TEST\] //' | sort) \
  <(rg '\[TEST\]' <合并>/ios/Runner --glob '*.swift' --glob '!_original_a_side/**' | sed 's/.*\[TEST\] //' | sort)
```

输出为差集（基准有、当前无），即需补回的描述。

## 修复

### Step 1: 定位当前 ko_bootstrap 实际位置

混淆后 `boot_paths` / `boot_urls` / `boot_links` 可能被改名并分散：

```bash
rg -l 'boot_paths|boot_urls|boot_links|bootstrapLinks|path_getAppConfig' <合并>/ios/Runner --glob '*.swift'
```

### Step 2: 读历史原文对照

```bash
git -C <合并> show <基准commit>:<历史 KoData 路径>
```

按描述（`API: 获取应用配置` / `URL: ...` / `Privacy Policy` 等）逐项与当前文件中调用行对应。

### Step 3: 补 4 行标记块

对每个缺失项，**只补标记，不改 PROD 值**：

```swift
// [TEST] <描述>
// <参考历史的 TEST 调用形式，整行被注释>
// [PROD] <描述>
<当前已经生效的 PROD 调用，保持不动>
```

**TEST 参考值**（仅占位、便于 `switch_env.sh` 工作）：

| 类别 | TEST 值 |
|------|---------|
| API path | `/config/...` 等历史标准路径 |
| URL | `test-*.bigegg.work` 系列 |
| appId | `6744892295` |
| ajToken | `hewhqhygv8qo` |
| ajPurchaseToken | `feb9rb` |
| pkg | `Bundle.main.bundleIdentifier ?? ""` |

### Step 4: 验证

```bash
rg -c '\[TEST\]' <合并>/ios/Runner --glob '*.swift' --glob '!_original_a_side/**' | awk -F: '{s+=$2} END{print s}'
```

应为 **19**（逻辑项）；若含防截屏双 init，grep 行数可能为 **20**，属正常。可选跑一次 `switch_env.sh` 验证切换效果。

### 防截屏（`[hrongyong:防截屏]`）专用结构

开关在 **两个 init**，不在 setup 方法内：

```swift
override init(frame: CGRect) {
    super.init(frame: frame)
    // [TEST] 防截屏
    print("防截屏关闭")          // TEST：占位，switch_env 打开
    // [PROD] 防截屏
    // ko_setupSecure()          // PROD：switch_env 打开
}

required init?(coder: NSCoder) {
    super.init(coder: coder)
    // [TEST] 防截屏
    print("防截屏关闭")
    // [PROD] 防截屏
    // ko_setupSecure()
}

private func ko_setupSecure() {
    if ko_shouldExclude() { return }   // iOS 15.1 等，无 [TEST]/[PROD]
    // UITextField.isSecureTextEntry …
}
```

| 环境 | init 行为 |
|------|-----------|
| TEST | 仅 `print` 占位，**不调用** `ko_setupSecure` / `qeBeginExportSession` |
| PROD | 注释 `print`，**调用** setup 方法 |

**反模式（759160b 误修）**：init 无条件 `qeBeginExportSession()`，仅在方法内放 `print` 标记——TEST 包仍会执行 secure 逻辑。

## NetGate config 响应 URL：勿整段删除四行块

> **删「嵌套重复」≠ 删整块 `[TEST]/[PROD]`**。Swaioo 2026-07-08 实案：误删导致测试环境 oauth 空 key 加密。

| 项 | 说明 |
|----|------|
| **现象** | 测试环境接口「无法用正常密钥解密」；oauth `encryptKey` 为空 |
| **根因** | `KoNetGate.m`（或混淆后等价类）响应 `code==0` 分支里 **config URL 检查的整段四行块被删**，只留 PROD `containsString` → `switch_env test` 无法切换该检查 → `resolveConfigData` 不触发 → `ko_cipherKey` 空 |
| **修复** | 补回标准四行块（TEST if 注释 + PROD if 生效 + 共用 resolve body），再跑 `switch_env test` |
| **检测** | `rg "resolveConfigData\|TrimuvCalendarGap" ios/Runner --glob '*.{m,swift}' -A6` 确认 `[TEST] API: 获取应用配置` 四行块存在 |
| **案例** | Swaioo `SwuvaStepuvCounterView.m` 误删 `efbe62c` · 修复 `faf13c9` · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-oauth-empty-key-fix-20260708]] |
| **交叉** | 嵌套重复删内层：Nailoo/Ordiio `KoRE06_2.swift` `bundleId.isEmpty`（`63d82ea`/`7707986`）· 会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包B面checklist-20260706]] |

## 提交信息

```
fix(ios): 恢复环境切换标记

KoAst regroup 后 [TEST]/[PROD] 标记块丢失 <N> 个，按 <基准commit> 补回：
- <文件>: <描述>
- ...
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
