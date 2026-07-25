# Bakioo Coin Store 小屏购买按钮溢出（2026-07-03）

| 项 | 结论 |
|----|------|
| **现象** | 320pt 宽下 Regular 网格卡 `Column` **纵向溢出 ~27px**；购买价 pill 被裁切 |
| **根因** | `childAspectRatio: 1.18` 单元格内高不足（~96px 内容区 vs ~123px 内容）；`KaibuSlantKabCardiu` 左条 14px + padding 再压缩 |
| **修复** | ① Regular 改 **`mainAxisExtent: 148`**（弃 aspectRatio）② 卡内紧凑：28 icon · 单行 `N coins` · **`Spacer` + compact Buy pill** ③ Promo 卡同样 `Spacer` + `kabCompact` + `Flexible` save badge |
| **测试** | `kaibuPumpCoinStoreLayer` + `kaibuExpectNoLayoutOverflow`；`coin_store_test.dart` 断言 320/375/390 无 overflow |
| **文件** | `kaibu_coin_kab_store.dart` · `test/helpers/kaibu_test_harness.dart` · `test/flows/coin_store_test.dart` |

**勿**：仅 `FittedBox` 价签而不增格高——Column 总高仍超约束。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
