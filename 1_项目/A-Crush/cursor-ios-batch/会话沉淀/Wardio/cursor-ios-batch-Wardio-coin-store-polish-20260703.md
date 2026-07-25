# Wardio Coin Store 内购页布局重构（2026-07-03）

| 项 | 结论 |
|----|------|
| **对齐** | `视觉蓝图.md` §15 · `本包视觉锁.json` oat+taupe · `Flutter UI规范.md` §8 · Capsule Cove 余额卡 |
| **余额卡** | 镜像 Profile：渐变 + 56px 金币圆槽 + `AnimatedSwitcher` + Capsul coins 单位 + free exports pill + 卡内 refresh + 水印图标 |
| **Regular** | **四层 Flow 列表**（Starter / Studio / Vault / Capsule reserve）替代 2 列网格；行内 DM Serif 40pt 数字 + staggered inset（0/12/24）+ `WrduiStaggereduiDivider`；导出 hint（`~N capsule exports`）；精选行 `sparkline_wrd_kpi_band` 底纹；`04Capsul`→Top pick、`11Capsul`→Best value |
| **Promo** | 横滑 **252×196** 渐变横卡 + 左 5px 色条 + `Save %` + 划线原价 + 角标轮换 + **`OutlinedButton`「Get deal ·」**（与 Regular 渐变 Buy 区分） |
| **分区** | `WrduiSectionuiHeader` 支持 `wrduiSubtitleui`；标题/副标题 `Expanded` + `ellipsis` |
| **partial query** | 无 `ProductDetails` **不禁用** Buy；点击前检查 → SnackBar 提示 refresh（**取消购买不弹**） |
| **购买 loading** | `ModalBarrier onSurface@45%` + 居中 `WrduiFlowuiPanel` level2 + 金币圆槽 + `CircularProgressIndicator` + labelSmall |
| **查询 loading** | 余额卡 refresh 位切换为 20px spinner（`wrduiQueryingui`）；catalog 始终展示 |
| **购买逻辑** | lazy init listen；query `finally` 清 querying；loader 绑 `purchaseInProgress`+`loaderVisible`；stream cancel/error/canceled 均 `_wrduiFinishuiPurchaseCycle`；无 `showDialog`/`.timeout`/`Timer` |
| **勿改** | IAP lazy init / buyConsumable / loader guard |
| **踩坑** | 取消购买勿用 `wrduiBuyui` 返回值弹 SnackBar；须在点击前查 `ProductDetails` |
| **文件** | `wrdui_coinui_store_layer.dart` · `wrdui_sharedui_widgets.dart` · `wrdui_tokenui_service.dart` |
| **会话全链** | `cursor-ios-batch-Wardio-hukess-coin-store-session-20260703.md` |

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
