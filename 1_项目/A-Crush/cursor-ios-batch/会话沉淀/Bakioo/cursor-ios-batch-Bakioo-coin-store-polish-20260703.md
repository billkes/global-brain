# Bakioo Coin Store 内购页美化（2026-07-03）

| 项 | 结论 |
|----|------|
| **对齐** | `视觉蓝图.md` §15 · §281 · `Flutter UI规范.md` §8 · Batchroom Kitchen Wallet 叙事 |
| **余额卡** | primary→primaryContainer 渐变 + 斜切左条 + 水印金币 + `AnimatedSwitcher` 数字 + coins 单位 + **右上角 refresh** |
| **分区** | 4×22 primary 竖条 + 副标题（Regular / Limited-Time Promo） |
| **Regular** | `KaibuSlantKabCardiu` 2 列网格（**aspectRatio 1.18**）+ halftone 金币槽 + 渐变 Buy pill；1089→Top pick、14990→Best value 角标 |
| **Promo** | **232×168** 横滑大卡 + 内容撑满 + 斜切左条 + Save % pill + 划线原价 + Deal/Limited/Baker's pick 角标 `Stack(clipBehavior: Clip.none)` |
| **查询中** | 静态 skeleton 占位（未加 shimmer 依赖） |
| **partial query** | Store 可用但 query 有误 → info 斜卡；无 `ProductDetails` 的 SKU **Buy 禁用** |
| **购买遮罩** | **halftone 圆环 + 920ms stretch pulse** + 中心 `CircularProgressIndicator`；barrier `onSurface@45%` |
| **测试** | `test/flows/coin_store_test.dart`（init 不闪退 + 滚动至 Promo/脚注 + **320/375/390 无 overflow**） |
| **勿改** | IAP lazy init / buyConsumable / loader guard 逻辑；**禁止** App 侧 `.timeout` / `Timer` |
| **文件** | `kaibu_coin_kab_store.dart` · `kaibu_iap_kab_presenter.dart` |

**续会话审计收尾**：见 `cursor-ios-batch-Bakioo-coin-store-iap-audit-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
