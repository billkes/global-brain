---
name: check-flutter-legal-urls
description: >-
  A 面研发 check 第 4 步：检测并修复单个 Flutter 工程的隐私协议、用户协议在线文档链接配置。
  覆盖 legal_urls 常量、欢迎页/设置页 WebView 入口、产品文档 `{应用全称}.md` 占位符回填。
  禁止 assets/legal 本地 Markdown 与 loadHtmlString 展示协议。
  当用户提到「协议链接」「隐私协议 URL」「用户协议 URL」「Link Placeholder」
  「legal_urls」「ios-protocol-links」「assets/legal」时使用。
---

# 04 Flutter 协议链接

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 `/cib-协议链接` 命令的关系：本步是 **A 面 checklist 内的检测+修复编排**；命令侧重「用户已提供 URL 时一次性写入」。检测逻辑一致，修复时**须由用户提供两条可访问 URL**，禁止臆造。

## 硬性规范（禁止本地 Markdown 协议）

| 禁止 | 必须 |
|------|------|
| `assets/legal/*.md` 目录或 pubspec 声明 | `*legal*url*` 常量存 HTTPS URL |
| `loadHtmlString` + `rootBundle.loadString` 展示协议 | `loadRequest(Uri.parse(url))` |
| 常量/代码引用 `assets/legal/` | 欢迎页 + 设置页引用同一套 URL 常量 |

根目录 `{主名字} Privacy Agreement.md` / `User Agreement.md` 为**文档产物**，不打包进 App，与 `assets/legal/` 无关。

## 检测

### Step 1: 禁止本地 legal 资产

```bash
test -d <项目>/assets/legal && echo ❌
rg 'assets/legal' <项目>/pubspec.yaml <项目>/lib --glob '*.dart'
rg 'loadHtmlString' <项目>/lib --glob '*legal*'
```

| 情况 | 判定 |
|------|------|
| 存在 `assets/legal/` 目录 | ❌ |
| `pubspec.yaml` 声明 `assets/legal/` | ❌ |
| 任意 `lib/**/*.dart` 引用 `assets/legal/` | ❌ |
| legal WebView 使用 `loadHtmlString` | ❌ |

### Step 2: 定位 legal URLs 常量

```bash
find <项目>/lib -iname '*legal*url*' -o -iname '*legal_urls*' | sort
rg -n 'privacy|Privacy|userAgreement|terms|Terms' <项目>/lib --glob '*legal*' --glob '*.dart'
```

典型路径：`lib/{prefix}_{name}/{prefix}_skin/{prefix}_legal_urls.dart`（或本包 `vaion_core` 等等价目录）。

| 情况 | 判定 |
|------|------|
| 无 `*legal*url*` 常量文件 | ❌ |
| 常量仍为 `*.app/privacy*` / `*.app/terms*` 模板域 | ❌ |
| 隐私与用户协议 URL 相同（非用户明确要求） | ⚠️ 提示确认 |

### Step 3: 欢迎页 / 设置页入口

```bash
rg -n 'Privacy Policy|User Agreement|Terms of Service|LegalWeb|legal_web' <项目>/lib --glob '*.dart'
rg -n 'loadRequest' <项目>/lib --glob '*legal*'
```

| 场景 | 正确 | 常见错误 |
|------|------|----------|
| WebView 加载 | `loadRequest(Uri.parse(url))` + JS 已启用 | `loadHtmlString` 读本地 md |
| 欢迎页协议入口 | 引用 legal URLs 常量 | 硬编码 URL 或 asset 路径 |
| 设置/Profile 隐私入口 | 与欢迎页**同一 URL 常量**（只读） | 另一套链接或本地 md |

### Step 4: 产品文档 `{应用全称}.md`

```bash
ls <项目>/*' - '*' & '*.md' 2>/dev/null
rg -n 'Link Placeholder|\[App Name\]|此处预留协议链接' <项目>/*.md
```

文件名格式：`{主名字} - 副标题词1 & 副标题词2.md`（与 `{主名字} Privacy Agreement.md` 同级）。

| 情况 | 判定 |
|------|------|
| 文件不存在 | ❌（需先跑文档生成） |
| 含 `[Link Placeholder]` / `[App Name]` | ❌ |
| 两条 HTTPS URL 未填满 | ❌ |

目标格式：

```markdown
- {主名字} Privacy Agreement: {隐私协议 URL}
- {主名字} User Agreement: {用户协议 URL}
```

### Step 5: 自动校验（推荐）

```bash
python3 scripts/audit_legal_urls.py <项目>
```

见 [scripts/audit_legal_urls.py](scripts/audit_legal_urls.py)。退出码：`0`=已配置，`1`=仍有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| 本地 legal 残留 | N | assets/legal / pubspec / 孤儿常量 |
| 常量占位/缺失 | M | ... |
| 产品文档占位 | 是/否 | ... |
```

无问题 → ✅ N/A 或 ✅ 通过。

## 修复

**前置**：用户须提供两条完整 URL（隐私协议、用户协议）。未提供 → 中止修复，输出「请提供隐私协议与用户协议链接」。

1. **`<lib>` legal URLs 常量**：写入用户 URL，保持项目原有类名/字段命名；隐私与用户协议各一条。

2. **WebView 层**：若仍 `loadHtmlString` + `assets/legal/`，改为 `loadRequest(Uri.parse(url))`；保留 `JavaScriptMode.unrestricted`、SSL `proceed`、加载进度与 Retry。

3. **欢迎页 + 设置页**：所有 Privacy / User Agreement 入口改为引用常量（禁止硬编码第二套 URL）。

4. **产品文档**：更新 `<项目>/{应用全称}.md`，删除 `*(此处预留协议链接...)*` 及占位符文本。

5. **清理本地 legal 残留（必做）**：
   - 删除 `<项目>/assets/legal/` 整个目录
   - 从 `pubspec.yaml` 移除 `assets/legal/` 声明
   - 删除 `*AgreementAsset` / `privacy*Asset` 等指向 `assets/legal` 的孤儿常量
   - 更新 `self-review-report.md` 中仍写「本地 md 协议」的描述

6. **验证**：

   ```bash
   python3 scripts/audit_legal_urls.py <项目>
   ```

7. **真机冒烟（OneDrive / docs.qq / Google Docs）**：点 Welcome 与 Profile 各一次 Terms + Privacy；若 `didReceiveAuthenticationChallenge` 闪退 → **`2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md`**（非 URL 问题）。

## 提交信息

```
fix(legal): 配置隐私协议与用户协议在线链接

- 更新 legal_urls 常量（隐私 + 用户协议）
- 欢迎页/设置页 WebView 统一引用在线 URL
- 删除 assets/legal 本地 Markdown 与 pubspec 声明
- 回填 {应用全称}.md 协议链接
```

## 常见模式（参考）

| 模式 | 处理 |
|------|------|
| 仅有 `de_legal_urls` 模板域 | 替换为用户 kdocs/docs.qq/OneDrive 等 |
| 常量文件在 `skfei_skin` 外（Vinioo `vaion_core`） | 按本包实际目录，不强行挪到 `_skin` |
| 代码已在线 URL 但 `assets/legal` 仍残留 | 删目录 + pubspec + 孤儿常量 |
| 欢迎页底部多余 Terms/Privacy 按钮 | 若与 Checkbox 富文本重复，按产品要求保留合规结构 |
| 隐私与用户协议 OneDrive 短链相同 | 仅当用户明确提供相同链接时接受 |
| 批次从本地 md 切在线（20260626 四包） | 删 `assets/legal/` + pubspec 声明；`*legal_urls*` 常量写 HTTPS；欢迎页/设置 **WebView `loadRequest`**；产品 `{应用全称}.md` 回填两条 URL（Nibioy / Annioo / Slidoo / Quotoo 已统一） |
| 87-0630 四包协议回填（20260630） | Knitio→Google Docs；Passoo→docs.qq；Steepo→OneDrive 短链；Pureio→kdocs；常量路径见 `1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`；Steepo 常量在 `rised_asset_paths.dart` 非独立 `*legal_urls*` 文件 |
| Treloo 87-0701 Google Docs | 隐私 `1GdeV1ll…/view`、用户 `1tkpsgIg…/view`；常量 `lib/vntar_treloo/vntar_skin/vn_legal_links_ar.dart`（`vnPrivacyUrlAr`/`vnTermsUrlAr`）；产品 `Treloo - Vintage & Fit.md`；**文件名 `legal_links` 非 `legal_urls`** → `audit_legal_urls.py` 可能误报缺失 |
| Petloo 87-0701 OneDrive | 隐私/用户各一条 `1drv.ms/w/c/7d8ba11f…` 短链；常量 `lib/teqpe_petloo/teqpe_shell/teqpe_legal_urlsqe.dart`（`TeqpeLegalUrlsqe`）；产品 `Petloo - Paw & Archive.md`；**回填后真机 WebView 崩** → 见 `2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md`（锁 wkwebview 3.17 + `setOnHttpAuthRequest` + 延后 load） |
| Braoio 87-0701 docs.qq | 隐私 `DQ2R6ZUdFUEN4SGNa`、用户 `DQ3R1ZnhGbHFEYnFW`；常量 `lib/bepy_braoio/bepy_core/bepy_legal_epy_urls.dart`（`LegalEpyUrls.privacyepyUrl` / `termsepyUrl`）；产品 `Braoio - Simmer & Gather.md`；替换前为 Google Sites；legal widget test 断言域改 `docs.qq.com` |

## 附加资源

- 校验脚本：[scripts/audit_legal_urls.py](scripts/audit_legal_urls.py)
- WebView 真机闪退：`2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md`
- 批次命令：`cursor-ios-batch/docs/commands/协议链接命令.md`

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
