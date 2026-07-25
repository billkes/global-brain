# Inkloo Coin Store 修复与布局（2026-07-02 对话）

> 包：`output/Inkloo-Flutter/Inkloo/` · 文件：`uy_coin_store_view_pj.dart`

## 1. 进页闪退 + 二次点击无效

| 项 | 内容 |
|----|------|
| **现象** | Atelier → Coin Store 闪进闪退；再点无反应 |
| **根因** | `_uyTryPopLoaderPj()` 在 `uyOnStateChangedPj` 里条件为 `!buying && purchaseLoaderShown==false`；**IAP init/query** 满足该条件 → `Navigator.pop()` 关掉内购页 |
| **修复** | View 侧 `_uyLoaderVisiblePj`：仅 `showDialog` 前 true；pop 前校验并清零 |
| **沉淀** | `2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls.md` §进页 init 误 pop · `#07` 内购 loading SKILL |

## 2. 双区差异化布局

| 区 | 形态 |
|----|------|
| **Regular** | 竖向账本 panel（容器 + Divider + 行：色条 / coin 圆标 / 数量 / 价钮） |
| **Promo** | 横向 268px 渐变展示大卡（Limited 角标、划线原价、Get deal） |

合规：两区独立；非两区同为普通竖向单列表。

## 3. Regular 价钮对比度

- **勿** `FilledButton.tonal`（灰褐底 + 深字）
- **用** `FilledButton` + `primary` / `onPrimary` + `FontWeight.w700`

## 4. 测试

- `test/pages/coin_store_test.dart`：首屏断言 Regular；Promo 用 `scrollUntilVisible('Limited-Time Promo')`
- 回归：`flutter test test/pages/coin_store_test.dart` → 3/3

## 5. 充值卡死 + spinner 不转（2026-07-02 续）

| 项 | 内容 |
|----|------|
| **现象** | 点档位 → Processing 弹窗 → 整页卡死、不转、Apple 支付不出 |
| **根因** | `uyShowLoaderPj` 内 **`await showDialog`** 阻塞 `buyConsumable`；`FaIcon(spinner)` 静态 |
| **修复** | showDialog **勿 await** + `endOfFrame`；改 `CircularProgressIndicator`；service 加 cancel/generic catch |
| **沉淀** | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-内购充值卡死.md`** · `Flutter-iap-storekit-pitfalls.md` §购买中 loading · `#07` §showDialog await |

## 关联

- `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` §Coin Store
- `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-内购充值卡死.md`
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Inkloo Coin Store

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
