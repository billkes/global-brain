# Hathoo OC · 本地调试蓝屏 + 双击放大镜去风味（20260709）

> 包：Hathoo · `h5_oc_shell` · 产出 `output/Hathoo-OC/Hathoo/`

## 现象

| # | 现象 |
|---|------|
| 1 | Xcode Run 后长期蓝屏（`#2563EB` Launch Veil），日志仅 WebKit/StoreKit 噪音 |
| 2 | 修复首屏后，非输入区快速双击页面放大；第二下长按出现 iOS 文本放大镜 |

## 根因

### 1. 蓝屏

| 项 | 说明 |
|----|------|
| **壳行为** | `HahvHostController` 加载 `register.json` 的 `h5EntryUrl`，等 H5 `shellReady` 才撤 Veil |
| **登记 URL** | 原为 `http://127.0.0.1:8080/`（根路径） |
| **本地服务** | `python3 -m http.server 8080` 在 `/` 返回 **Directory listing**，非 `hahv_entry.htm` |
| **结果** | H5 `boot()` 未执行 → 无 `shellReady` → Veil 不撤 → 用户见纯蓝屏 |
| **误判** | 浏览器访问 `localhost:8080/` 见目录列表，易误以为「服务已通」；须打开 `…/hahv_entry.htm` 才验 H5 |

日志中 `UIScene lifecycle`、`SKPaymentQueue Code=12`、`WebContent process took X seconds` **与蓝屏无关**。

### 2. 双击放大 / 放大镜

| 层 | 说明 |
|----|------|
| **H5 缺口** | entry 缺 `maximum-scale=1, user-scalable=no`、`-webkit-touch-callout: none`、head 双击守卫 |
| **WK 默认** | scrollView 双击 smart zoom + 原生文本交互 |
| **规范** | 见 [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]；**禁止**全局 `isTextInteractionEnabled=false`（阻断 input） |

## 修复

### 蓝屏（登记 URL）

`Hathoo/Hathoo/register.json` + `本包登记信息.json`：

```json
"h5EntryUrl": "http://127.0.0.1:8080/hahv_entry.htm",
"h5EntryUrlDev": "http://127.0.0.1:8080/hahv_entry.htm"
```

改后 Clean Build；本地 `h5_site/` 须 `python3 -m http.server 8080` 保持运行。

### 双击去风味

| 层 | 文件 | 要点 |
|----|------|------|
| H5 | `h5_site/hahv_entry.htm` | viewport `user-scalable=no`；L0 touch-callout / touch-action；head 守卫（`touchend` 仅 320ms 双击拦截，输入框除外） |
| OC | `HahvHostController.m` | `minimumZoomScale`/`maximumZoomScale`=1；递归禁用 scrollView 内 `numberOfTapsRequired==2` 手势；`didFinishNavigation` 再 strip |

## 验证

- [ ] 浏览器 `http://localhost:8080/hahv_entry.htm` → Splash → Welcome
- [ ] App Clean Build Run → 同上，Veil 撤除
- [ ] 非输入区快速双击无放大、无放大镜；`input`/`textarea` 仍可输入

## 关联

- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]] — 本地 dev URL 须含 entry 文件名（§本地调试）
- [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] — blockFastDoubleTap 仅 touchend
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-h5-entry-js语法空白屏-20260709]] — 另一类空白屏（JS SyntaxError）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
