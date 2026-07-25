# Prepoo · h5_swift_shell 本地实现 · Glass 视觉 · Plaza · IAP

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`（ChicVerse 系 Hybrid：Swift WKWebView + Vue 3 H5）  
> 批次：`task.csv` 仍登记 **tool_flutter + Supply00**；本地产出为 **h5_swift_shell 手工克隆**，非 `output/Prepoo-Flutter/`

## 背景

用户在 Cursor 本地从 ChicVerse/BloomDiary 架构复制 Prepoo，完成 P0 功能后连续三轮视觉与验购：

1. Hub 参考图 **Glass Desk** → 全项目玻璃拟态升级  
2. **Bridge Plaza** `#/plaza` 隐藏验权页  
3. **v1 完整 IAP**（Prep Credits + 五消耗点 + 双区商店）  
4. 沙箱 **Product not found** → Plaza SKU 对齐 **`311400`**

## 交付摘要

| 模块 | 结论 |
|------|------|
| **视觉** | `global.css` Glass tokens；`DeskBg` 提至 `App.vue`；Splash/Onboard/Setup/全 Tab 继承 |
| **Plaza** | `#/plaza`；Settings「Desk bridge tools」+ 版本 2s/5×；Bridge 矩阵（媒体/分享/权限/IAP） |
| **IAP 目录** | `Supply00`–`Supply18` · `iap-catalog.generated.md` · `iap-products.json` |
| **商店 H5** | `#/app/me/credits` · Standard Packs + Limited Offers |
| **钱包** | IndexedDB `wallet` v2 · `services/wallet.ts` |
| **消耗点** | Term Report 导出 · 第3孩 · 模板导入 · What-If 保存 · 收据附件 |
| **iOS Bridge** | `IAPManager.swift` StoreKit 2 · `purchase` / `getProducts` |
| **沙箱包名** | `test.duckegg.ios`（`project.pbxproj`） |
| **Plaza 测购 SKU** | **`311400`**（与 Hathoo/Quiloo 惯例一致；正式店仍 `Supply*`） |
| **登记** | `本包登记信息.json` · `PRODUCT.md` §16 |

## 1. Glass Desk 全局视觉

- 用户意图：Hub 参考图驱动**全项目**视觉，非单页  
- `App.vue` 挂载 `DeskBg`；`MainLayout` 移除重复  
- TabBar 磨砂、`.glass-card` / `.glass-action` / `.due-calendar` 等迁入 `global.css`  
- Onboard slide 包 `glass-card`；Settings/Remind/Budget 去重复 scoped CSS  

**关键路径**：`h5/src/styles/global.css` · `components/DeskBg.vue` · `views/hub/HubView.vue`

## 2. Bridge Plaza

- 规范：[[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]  
- 路由：`#/plaza`（MainLayout 外，无 TabBar）  
- 入口：Settings Colophon + 版本号长按/连点  
- Bridge：`pickImage` · `takePhoto` · `shareText` · `sendFeedback` · 权限 · **Test Purchase**

## 3. IAP v1（Prep Credits）

### 3.1 合规

- 仅 **Consumable** · 无恢复购买 · 余额 H5 IndexedDB  
- 货币 UI：**Prep Credits**

### 3.2 消耗矩阵

| 功能 | 免费/学期 | 消耗 |
|------|-----------|------|
| Term Report 导出 | 2 | 50 |
| 第3个孩子起 | 2孩免费 | 200 |
| 模板导入 | 1 | 30 |
| What-If 保存 | 3 | 20 |
| 收据附件 | 10 | 10 |

### 3.3 职责切分

- H5：商店 UI · Loading · 扣费 · 余额展示  
- Swift：`IAPManager` · 幂等 `UserDefaults` · `completePurchase` · 回调 `{ productId, transactionId }`  
- H5 按 catalog 加币  

## 4. 沙箱：311400 vs Supply00

### 现象

Plaza **Test Purchase** 报 `Product not found`（曾用 `Supply00`）。

### 根因

- 团队沙箱固定 SKU **`311400`** 挂在 **`test.duckegg.ios`**  
- `IAPManager.productIds` 未包含 `311400` → `Product.products(for:)` 空  

### 修复

| 层 | 动作 |
|----|------|
| Plaza | `purchase('311400')` |
| `IAPManager.swift` | `productIds` 加入 `"311400"` |
| `iapCatalog.ts` | `getIapProduct('311400')` → Plaza 测试 100 credits |
| 商店 | 仍用 `Supply00`–`Supply18` |

### 复测

1. Clean · 删 App 重装  
2. Bundle ID = `test.duckegg.ios`  
3. 沙箱 Apple ID  
4. Plaza → Test Purchase  

## 5. 与 batch 登记差异（待对齐）

| 项 | task.csv | 本地 Prepoo |
|----|----------|-------------|
| 包类型 | tool_flutter | h5_swift_shell |
| 代码库 | Prepoo-Flutter.git | Desktop/Prepoo h5+ios |
| 首个商品Code | Supply00 | 一致 |
| Plaza SKU | （规范 311400） | 已对齐 |

## 6. 关联文件（工作区）

```
Prepoo/
├── iap-catalog.generated.md
├── iap-products.json
├── ios-iap-page-schemes.md
├── 本包登记信息.json
├── PRODUCT.md
├── h5/src/data/iapCatalog.ts
├── h5/src/services/wallet.ts
├── h5/src/views/PlazaView.vue
├── h5/src/views/me/CreditsStoreView.vue
└── ios/Prepoo/Bridge/IAPManager.swift
```

## 7. 待办（未在本会话完成）

- [ ] `npm install` / 真机全链路回归  
- [ ] Xcode Capabilities → In-App Purchase  
- [ ] 提审前 Plaza 入口下线（Quiloo 规范）  
- [ ] 正式包名切回 `com.prepoo.app` 时重建 Connect IAP  
- [ ] batch `output/Prepoo-Flutter` 与本地 h5_swift_shell 架构对齐决策  

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-测试包名与Plaza内购-20260709]]
