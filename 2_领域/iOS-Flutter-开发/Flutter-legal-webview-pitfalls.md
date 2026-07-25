# Flutter 协议 WebView 踩坑（iOS）

> 与 A 面 checklist **第 4 步协议链接**配合：URL 填好后，真机点 Terms/Privacy 仍可能闪退。  
> 项目本地详述：`cursor-ios-batch/docs/Flutter常见陷阱.md` §6。  
> 协议 URL 检测/回填：`2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL.md`。

---

## 现象

欢迎页或 Keeper Hub 点 **Terms of Service / Privacy Policy** 后 App 立即崩溃（真机常见；Google Docs、腾讯文档、**OneDrive 短链**均可能触发）：

```
didReceiveAuthenticationChallenge was null, expected non-null URLAuthenticationChallenge
webview_flutter_wkwebview ... Fatal error ... Lost connection to device
```

---

## 根因（2026-06～07 已验证）

| 因素 | 说明 |
|------|------|
| **wkwebview 3.18+ pigeon 回归** | `pub get` 可能解析到 3.22+；认证挑战桥接传 null |
| **入树前 loadRequest** | controller 创建后立即 `loadRequest`，WebView 尚未挂载 |
| **误用 setOnSSlAuthError** | 3.17.x **无此 API**；3.18+ 单独调用也无法根治 pigeon 回归 |

仅实现 `NavigationDelegate.onHttpAuthRequest` **不够**；须 iOS 侧 **`await WebKitNavigationDelegate.setOnHttpAuthRequest`** 双保险。

---

## 修复清单（必须全部具备）

1. `pubspec.yaml` 显式依赖 `webview_flutter` + `webview_flutter_wkwebview`
2. **`dependency_overrides: webview_flutter_wkwebview: 3.17.0`**（锁定，勿用 3.18+ 直至上游修复）
3. 异步初始化：`WebViewController.fromPlatformCreationParams` + `WebKitWebViewControllerCreationParams`
4. `NavigationDelegate.fromPlatformCreationParams` + **`onHttpAuthRequest: (r) => r.onCancel()`**
5. iOS：**`await (navDelegate.platform as WebKitNavigationDelegate).setOnHttpAuthRequest(...)`**
6. **勿调用** `setOnSSlAuthError`（3.17 未实现）
7. **`WidgetsBinding.instance.addPostFrameCallback`** 后再 `loadRequest`（WebViewWidget 首帧入树后）
8. `JavaScriptMode.unrestricted`；加载失败 Retry 按钮

改完执行：

```bash
flutter pub get && cd ios && pod install
```

---

## 已验证案例

| 包 | 批次 | 协议托管 | Legal WebView 文件 | 索引 |
|----|------|----------|-------------------|------|
| Steepo | 87-0630 | OneDrive 短链 | `rised_legal_web_layer.dart` | `1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md` |
| Petloo | 87-0701 | OneDrive 短链 | `teqpe_dialog_gateqe.dart`（`TeqpeLegalWebqe`） | `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md` |

**Petloo 特例**：Legal WebView 与权限/金币弹窗同文件 `teqpe_dialog_gateqe.dart`；协议常量在 `teqpe_shell/teqpe_legal_urlsqe.dart`（非 `_skin` 桶，按本包维度锁即可）。

---

## 检测命令

```bash
grep -n 'webview_flutter_wkwebview' pubspec.yaml pubspec.lock
grep -n 'setOnSSlAuthError\|setOnHttpAuthRequest\|addPostFrameCallback' lib/**/*legal* lib/**/*dialog* 2>/dev/null
```

| 情况 | 判定 |
|------|------|
| `pubspec.lock` 中 wkwebview ≥ 3.18 且无 override | ⚠️ 真机高风险 |
| 存在 `setOnSSlAuthError` 且无 override 3.17 | ❌ |
| `loadRequest` 在 `setState(_ready=true)` 之前同步调用 | ❌ |
| 仅有 `onHttpAuthRequest`，无 `await setOnHttpAuthRequest` | ⚠️ 建议补齐 |

---

## 与协议链接步骤的关系

| 步骤 | 负责 |
|------|------|
| 04 协议链接 | HTTPS URL 常量 + 产品 MD 回填 + 禁止 `assets/legal`（批次 / 单分支，**无** LanLin merge） |
| 事后传播 | 独立仓换链 + 多 release 线 merge → `2_领域/iOS-Flutter-开发/Flutter-内购独立仓-协议链接事后传播.md` |
| 本文 | URL 已填仍闪退 → 按上表改 WebView 层 + 锁 wkwebview 3.17 |

回填 OneDrive / docs.qq 后**务必真机点一次** Terms 与 Privacy，不要只跑 VM smoke test。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
