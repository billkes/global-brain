# Wardio hukess 会话沉淀 — Coin Store 全链路（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

---

## 会话任务链

1. **内购页布局重构**（差异化不足）→ 余额卡 / Regular / Promo 分区强化  
2. **列表展现重构**（符合 oat+taupe 视觉）→ Regular 2 列网格改四层 Flow 列表  
3. **Buy 禁用策略** → 不因 `ProductDetails` 缺失禁用；点击前 SnackBar  
4. **购买逻辑 + loading 审计** → 修取消误弹 Toast；补齐购买/查询 loading 视觉  

---

## Assets 检测

| 项 | 结果 |
|----|------|
| `panel_raster_tj/` | disk=7，与 `WrduiAssetuiLane` 引用一致 |
| 内购页新增引用 | `sparkline_wrd_kpi_band`（精选行底纹，BlendDesk 同款用法） |
| 无需补图 | icon_raster_wl 空目录，代码未引用 |

---

## UI 终态摘要

### 余额卡
- 镜像 Capsule Cove：渐变、56px 金币圆槽、`AnimatedSwitcher`、`Capsul coins`、free exports pill、水印、卡内 refresh  
- **查询中**：refresh 图标 → 20px `CircularProgressIndicator`（`wrduiQueryingui`）

### Regular Packs（列表）
- **四层 Flow Panel**：Starter / Studio / Vault / Capsule reserve  
- 行：DM Serif 40pt 数字 + staggered inset（0/12/24）+ 层内 `WrduiStaggereduiDivider`  
- 中间：`~N capsule exports`（coins÷12）  
- 精选：`04Capsul` Top pick、`11Capsul` Best value + `sparkline_wrd_kpi_band` 底纹  
- 右侧：渐变 `Buy ·` pill（仅支付中禁用）

### Promo
- 横滑 252×196 渐变卡 + 左色条 + Save% + 划线原价 + 角标轮换  
- `OutlinedButton`「Get deal ·」（与 Regular 区分）

### 共享组件
- `WrduiSectionuiHeader` 增 `wrduiSubtitleui`（`Expanded` + `ellipsis`）

---

## IAP 逻辑与 Loading（A 面 #07 对齐）

| 检查项 | 结论 |
|--------|------|
| lazy init + 页内 `purchaseStream.listen` | ✅ |
| query `finally` 清 `wrduiQueryingui` | ✅ |
| 无 `showDialog` await / `.timeout` / `Timer` | ✅ |
| 无 ProductDetails 不启 loader | ✅ |
| stream cancel/error/canceled + `onError` → `_wrduiFinishuiPurchaseCycle` | ✅ |
| loader 绑 `wrduiLoaderuiVisible` + `Obx` | ✅ |
| query 失败仍展示本地 catalog 价 | ✅ |
| error banner 仅 Store 不可用：`queryFailed && !storeAvailable` | ✅ |

### 踩坑修复
- **取消购买误弹 SnackBar**：原 `wrduiBuyui` 返回 false 统一提示「Product not available」→ 改为**点击前** `containsKey` 检查再 SnackBar；取消/失败只关 loader  
- **购买 loading 视觉**：裸 spinner → `onSurface@45%` + 居中 `WrduiFlowuiPanel` level2 + 金币圆槽（对齐视觉蓝图 § IAP Purchase Loading）

---

## 改动文件

- `lib/.../wrdui_coinui_store_layer.dart`
- `lib/.../wrdui_tokenui_service.dart`
- `lib/.../wrdui_sharedui_widgets.dart`

## 关联沉淀

- 细表：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-coin-store-polish-20260703.md`
- 欢迎页（同批次另会话）：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-welcome-polish-20260703.md`
- IAP 规范：`2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL.md` · `2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls.md`

## 手工复验

进 Coin Store → catalog 可见 → refresh 见 spinner → 模拟器点 Buy（无 SKU）见 SnackBar → 真机 Buy → Flow Panel loader → 取消后 loader 消失且无 Toast → 成功到账余额 `AnimatedSwitcher` 更新。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
