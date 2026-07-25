# Bakioo Coin Store 布局修复 + IAP 审计收尾（2026-07-03 · hukess-end）

**项目路径**：`cursor-ios-batch/output/Bakioo-Flutter/Bakioo`

---

## 本轮交付总览

| 主题 | 状态 | 说明 |
|------|------|------|
| Regular 网格行距过大 | ✅ | `childAspectRatio` 0.92→**1.18**（常量 `kabRegularAspectRatio`） |
| Promo 左条溢出 footer | ✅ | 车道高 196→**168**；卡片 `height: double.infinity` 撑满 |
| IAP 审计 #2 购买遮罩 | ✅ | halftone 圆环 + **920ms stretch pulse** + 中心 spinner |
| IAP 审计 #3 refresh | ✅ | 从 AppBar 移至**余额卡右上角** IconButton |
| IAP 审计 #4 widget test | ✅ | `test/flows/coin_store_test.dart` 2/2 |
| IAP 审计 #5 partial query | ✅ | `kabShowPartialQueryHint` + info 斜卡；`kabIsProductPurchasable` 禁用 Buy |
| IAP 审计 #6 长页 | ✅ | 测试 `scrollUntilVisible` Promo + 合规脚注；**不改 12 档 catalog** |
| demo_mock | ✅ | 模拟器 clear + import（iPhone 16 Plus 1） |
| 提交 | ✅ | `/hukess-commit` **5 commits**（demo / 详情拆分 / session / export / iap） |
| 自动化 | ✅ | `audit_iap_loading.py` pass |

---

## 布局常量（`kaibu_coin_kab_store.dart` · `_KabStoreVisuals`）

| 常量 | 值 | 用途 |
|------|-----|------|
| `kabRegularAspectRatio` | 1.18 | Regular 2 列网格，避免单元格过高留白 |
| `kabPromoCardWidth` | 232 | 横滑 Promo 卡宽 |
| `kabPromoLaneHeight` | 168 | 横滑容器 + 单卡高度 |

**根因**：Grid `childAspectRatio` 过小 → 行高远大于卡片内容；Promo Stack 左条 `bottom:0` 撑满固定高而内容区未填满。

---

## Presenter 增量（`kaibu_iap_kab_presenter.dart`）

- `kabNotFoundProductIds` ← `queryProductDetails.notFoundIDs`
- `kabShowPartialQueryHint`：Store **可用**且 query 有误/有 notFound 时提示（与 `kabShowQueryError` 互斥）
- `kabIsProductPurchasable(id)`：`ProductDetails` 存在才可 Buy（模拟器无 StoreKit 时全灰）

---

## Widget test（`coin_store_test.dart`）

1. Batchroom → Coin Store → pump×2 → **`Coin Store` 仍在**（防 init 误 pop）
2. `scrollUntilVisible` → `Limited-Time Promo` + Apple 合规脚注

**勿** `pumpAndSettle`（IAP stream）。

---

## Commits（`/hukess-commit`）

| SHA | 类型 | 摘要 |
|-----|------|------|
| `f6ea067` | feat(demo) | demo_mock 食谱 + 5 占位图 |
| `eb6c64d` | refactor(ui) | Heatshelf/Crumbvault 详情拆分 |
| `7fd58e6` | feat(ui) | Session Detail/Log + 主流程测试 |
| `b620d7a` | fix(export) | 导出预览 precache 食谱图 |
| `ebb2f49` | fix(iap) | Coin Store 遮罩/refresh/query/测试 |

---

## 关联

- 美化基线：`cursor-ios-batch-Bakioo-coin-store-polish-20260703.md`（已更新）
- IAP 踩坑：`2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls.md`
- 测试踩坑：`2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` §Coin Store IAP init

---

## 触发链

截图反馈 Regular 行距 + Promo 溢出 → 布局修 → `/hukess-start` IAP 审计 → 修 #2–#5 + 测试 → clear/import → `/hukess-commit` → `/hukess-end`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
