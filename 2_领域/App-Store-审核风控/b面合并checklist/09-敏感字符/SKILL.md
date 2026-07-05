---
name: check-sensitive-keywords
description: >-
  B 面合包 check 第 9 步（run Step 8 后）：加密后只扫 plist/entitlements/注释/lib 明文区；
  官方 SDK/API 豁免。全量 rg 仅 Step 8 未跑时使用。
---

# 09 敏感字符扫描

> 路径约定见主 `SKILL.md`。  
> **跑完 run 后定位**：Step 8 字符串加密后，Step 10 **已移除**全仓代码敏感字扫描。本步只扫 **明文区** + 注释，勿对 `.swift/.m` 业务体全量 rg 期望命中 URL/域名。

## 加密后扫描模式（Step 8 之后，默认）

**扫描范围（明文区）：**

```bash
cd <合并>
# 1) plist / entitlements / xcprivacy
rg -n 'ko_|isReview|reviewModel|reviewPkg|thirdPurchase' ios/Runner/*.plist ios/Runner/*.xcprivacy ios/Runner/*.entitlements 2>/dev/null

# 2) [TEST]/[PROD] 注释行（switch_env 依赖，应无 ko_ 等）
rg -n 'ko_|reviewPkg|thirdPurchase' ios/Runner --glob '*.{swift,m,h}' | rg '\[TEST\]|\[PROD\]|^[^/]*//'

# 3) Dart：lib/ 仍可能明文（A 面未加密部分）
rg --case-sensitive -n 'ko_|reviewModel|reviewPkg|thirdPurchase' lib --glob '!**/_original_a_side/**'
```

**勿做：** Step 8 后对 `<B面代码>` 全量 rg `review` / `https://` 并判 ❌——绝大多数命中为加密或官方 API 子串。

**可选 git 基线：** 对比 Step 4 commit 与 HEAD，看是否新增 `KoData`/`ko_` 类文件名（KoAst 后应已改名）。

## 全量模式（仅当 Step 8 未跑 / 用户明确要求）

**扫描范围**：`<合并>/lib`、`<合并>/ios/Runner`，**排除** `_original_a_side/`、`Pods/`、`build/`、`Flutter/ephemeral/`。

## 核心原则：官方 API 不算敏感

**凡 Apple / WebKit / StoreKit / Flutter 插件等官方 SDK 的固定 API 名、属性名、方法名、枚举 case——即使子串命中关键词，也一律 ✅ 豁免。**

理由：

1. **改不动**：系统框架符号不能重命名，改了编译不过或行为异常。
2. **不必花成本**：KVC 拆分键名、字符串拼接绕检等 workaround 无业务价值，反而降低可读性。
3. **与审核无关**：命中是因为 API 命名历史遗留，不是项目里的「审核开关/第三方支付」语义。

**AI 行为约束：**

- 检测到官方 API 命中 → **直接标 ✅，不列入待修表，不建议修改，不提交绕检 commit**。
- 仅对 **项目自定义** 的变量名、函数名、JSON 键、用户可见文案 等待修项输出给用户。

**如何辨认官方 API（满足任一即可豁免）：**

- 出现在 `import WebKit` / `#import <WebKit/...>` / `import StoreKit` 等系统头文件对应的类型调用链上（如 `WKPreferences`、`WKWebViewConfiguration`）。
- Apple 文档可查的 selector / property（[developer.apple.com](https://developer.apple.com/documentation/)）。
- Flutter 官方或 `webview_flutter` / `in_app_purchase` 等 pub 包公开 API（如 `JavaScriptMode`、`runJavaScript`）。
- `Pods/` 内第三方 SDK 符号（已在扫描排除范围，Runner 内调用其公开 API 同样豁免）。

---

## 关键词清单（仅针对项目自定义代码）

| 关键词 | 备注 |
|--------|------|
| `ko_` | KoAst 前缀，合包后通常已被改名前缀（`Foaimoi*`/`Sekei*` 等），残留即 ❌ |
| `struct LF` | LF 系列结构体 |
| `isReview` | 审核标记（**非**官方 API 的局部变量/字段） |
| `enum LF` | LF 系列枚举 |
| `review` | 审核相关字面量或自定义命名；**官方 API 见豁免** |
| `reviewModel` | 审核模型 |
| `reviewPkg` | 审核包 |
| `thirdPurchase` | 第三方支付 |
| `javaScript` | **大小写敏感**；官方 WebKit/Flutter API 见豁免，自定义标识 ❌ |

**判定规则：** 子串包含即**初筛命中**；再经「官方 API 豁免」过滤后，剩余项才计 ❌（`aaajavaScript` 等自定义拼接仍 ❌）。

---

## 检测

### Step 1: 初筛

```bash
cd <合并>
SCOPE="lib ios/Runner"
EXCLUDE="--glob '!_original_a_side/**' --glob '!Pods/**' --glob '!build/**' --glob '!Flutter/ephemeral/**'"

for kw in 'ko_' 'struct LF' 'isReview' 'enum LF' 'review' 'reviewModel' 'reviewPkg' 'thirdPurchase' 'javaScript'; do
  echo "=== $kw ==="
  rg --case-sensitive -n "$kw" $SCOPE $EXCLUDE
done
```

### Step 2: 过滤官方 API（必做）

对 Step 1 每条命中，问：**这是系统/插件固定符号，还是我们起的名字？** 前者剔除，不进入结果表。

### 官方 API 豁免清单（常见，非穷举）

**WebKit / WKWebView（含大写 `javaScript` 或 javascript 相关）：**

| 符号 | 说明 |
|------|------|
| `evaluateJavaScript` | 执行 JS |
| `javaScriptEnabled` | `WKPreferences` |
| `javaScriptCanOpenWindowsAutomatically` | `WKPreferences`，H5 `window.open` |
| `allowsContentJavaScript` | `WKWebpagePreferences`（iOS 14+） |
| `WKUserScript` / `addUserScript` | 注入脚本 |
| `"javascript:..."` | URL 协议字面量（全小写） |

**Flutter `webview_flutter` 等：**

| 符号 | 说明 |
|------|------|
| `JavaScriptMode.unrestricted` | 启用 JS |
| `runJavaScript` / `runJavaScriptReturningResult` | 执行 JS |

**易误判但通常可豁免（官方命名，非审核语义）：**

| 符号 | 说明 |
|------|------|
| `allowsLinkPreview` | 链预览，含 `Preview` 非小写 `review`；即使扫到也不改 |
| `SKStoreReviewController` / `requestReview` | App Store 评分 API，非 B 面审核包开关 |

> 遇到**未列出的**系统符号：查 Apple/Flutter 文档，确认是公开 API 即 ✅，**不要**为了过检去改。

### Step 3: 输出

仅输出 Step 2 过滤后的 ❌ 项；若全部为官方 API 或白名单 → 该项 **#9 ✅**。

---

## 修复

**AI 不得自动改名。** 仅对 Step 3 中的**非官方**命中，按格式列出，交用户决定：

```
| 关键词 | 文件 | 行 | 片段 | 是否官方API |
|--------|------|----|------|-------------|
| isReview | Foo.m | 12 | `id isReview = ...` | 否 → 待改 |
| javaScriptCanOpenWindowsAutomatically | Bar.swift | 20 | `prefs.javaScript...` | 是 → 忽略 |
```

建议替换策略（**仅非官方**自定义命名）：

- `ko_xxx` → 使用项目现有前缀（如 `Foaimoi*` / `Sekei*`）改名
- `review` / `isReview` / `reviewPkg` / `LF` → 改成业务无关命名
- `thirdPurchase` → 改成中性词如 `extPay`
- 自定义 `javaScript*` 标识 → 改成 `webScript` 等业务前缀

**禁止的「修复」方式（官方 API 尤其禁止）：**

- ❌ KVC `setValue:forKey:` + 拆分/加密键名
- ❌ 字符串拼接拼出官方 selector 绕扫描
- ❌ 为过检删掉必要的 WebKit 配置行

用户改完后回到检测步骤复查，直至非官方命中清零。

## 提交信息

```
refactor(b-side): 清理审核敏感字符

替换命中（仅自定义命名，不含官方 API）：
- <文件1>: <旧名> → <新名>
- <文件2>: ...
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
