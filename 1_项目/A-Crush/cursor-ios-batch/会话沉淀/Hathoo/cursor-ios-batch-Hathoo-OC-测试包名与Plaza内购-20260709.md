# Hathoo OC · 测试包名与 Plaza 内购

> 日期：2026-07-09  
> 包：`Hathoo-OC` · `h5_oc_shell` · OC WKWebView

## 现象

- Bridge Plaza **Test Purchase** 失败（`Product not found`）
- 沙箱测试 SKU 须为 **`311400`**
- 根因之一：Bundle ID 非团队固定测试包名，ASC 沙箱 `311400` 无法匹配

## 固定测试包名（第二大脑）

| 字段 | 值 |
|------|-----|
| **bundleId** | `test.duckegg.ios` |
| 出处 | `2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md` · demo-mock 多包惯例 |
| 沙箱 SKU | `311400`（Plaza 专用；正式店 `Hatha*`） |

## 修复

1. `Hathoo.xcodeproj/project.pbxproj`：`PRODUCT_BUNDLE_IDENTIFIER` → `test.duckegg.ios`（原误写 `duck.egg.test` / 曾用 `com.hahv.hathoo`）
2. `register.json` / `本包登记信息.json`：补 `bundleId: test.duckegg.ios`
3. Scheme StoreKit：`Hathoo/HathooIAP.storekit`（含 `311400` consumable）
4. `HahvPulseCredit.m`：商品查询失败回传 `invalidProductIds`

## 复测

1. **删 App 重装**（换包名后必须）
2. Xcode Scheme → Run → Options → StoreKit Configuration = `HathooIAP.storekit`（模拟器）
3. 或真机沙箱账号 + ASC `311400`（包名 `test.duckegg.ios`）
4. Settings 长按版本号 3s → Plaza → Test Purchase

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §7
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell内购商品ID与Native解耦-20260708]]
