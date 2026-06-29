# cursor-ios-batch 内购档位维护

> 真源：`A-Crush/cursor-ios-batch/assets/iap-products.json`  
> 生成逻辑：`batch/iap_catalog.py`（`REGULAR_COUNT` / `PROMO_COUNT`）

---

## 1. 当前档位结构（2026-06-29 起）

| 分区 | 档数 | JSON 路径 | 命名示例 |
|------|------|-----------|----------|
| 非促销 | **12** | `generalReserveSets.products` | Pro Upgrade 1–12 |
| 促销 | **8** | `advancedStockUnits.products` | Flash Upgrade 1–8 |
| **合计** | **20 SKU** | — | productId 自增 **00–19** |

常量（`batch/iap_catalog.py`）：

- `REGULAR_COUNT = 12`
- `PROMO_COUNT = 8`
- `TOTAL_PRODUCT_COUNT = 20`

旧版 **11+6=17（00–16）** 已废弃；勿按旧文档改价。

---

## 2. 表格 → JSON 对齐规则

1. **价格/金币/名称** 严格按运营表格；`name` 字段用表格「通用内购名称」。
2. **标签**：表格若无 hot/bigDeal 等列 → **`tags: []` 全空**，禁止沿用旧 JSON 或历史惯例自动加标签。
3. 促销档用 `promoPrice` + `originalPrice` + `coins`；常规档用 `price` + `coins`。
4. 改真源后同步改 `batch/iap_catalog.py` 档数常量（若结构再变）及 `docs/内购项列表参考.md`、`docs/内购批次维护.md` 中的档数描述。

---

## 3. 跑批时自动生成

每个 workspace 启动时会：

- 拷贝 `assets/iap-products.json` → workspace 根 + `assets/`
- 按 CSV「首个商品Code」生成 `iap-catalog.generated.md`（后缀式 `Pica00`→`Pica19` 或前缀式 `00Lattice`→`19Lattice`）
- 复制 `ios-iap-page-schemes.md`、`内购项列表参考.md`

Phase 3 静态校验：`lib/**/*.dart` 须包含 catalog 全部 productId。

---

## 4. 已产包同步（未重跑 batch 时）

对 `output/{批次}/{App}-Flutter/{App}/` 手动对齐：

| 文件 | 动作 |
|------|------|
| `iap-products.json`（根 + `assets/`） | 拷贝真源 |
| `iap-catalog.generated.md` | 用 `batch.iap_catalog.write_catalog_artifacts` 重生成 |
| `lib/**/**iap**.dart`（各包 catalog 类名不同） | 20 档 SKU，价/币与 catalog 一致，**无 tags** |
| `功能文档.md` | **Regular / Promotional** 两表与 catalog 一致；文内 `xx00–xx19` |
| `self-review-report.md` | 如有 SKU 范围描述一并改 |

**注意**：各包 Dart catalog 结构不同（如 `QeniwQeIapProduct`、`FlIapLaneYk`），需按包 patch，不能全局替换字符串了事。

**Python 提示**：`python3 -m batch.iap_catalog` 可能因 `import yaml` 失败；可 `importlib` 直接加载 `batch/iap_catalog.py` 调用 `write_catalog_artifacts`。

---

## 5. 提交策略

1. **A-Crush**：`assets/iap-products.json` + `batch/iap_catalog.py` + 相关 docs/tests  
2. **各 Flutter 仓**：单独 commit + push（Nibioy / Annioo / Slidoo / Quotoo 等）

87-0629 四包已于 2026-06-29 完成 20 档同步与去标签推送（commits：`8754c48`→`fca9435` 真源；各 Flutter 仓 `3917b84` 系列及后续 tag 修复）。

---

## 6. App Store Connect

每包在 ASC 需配置 **20 个消耗型** productId，与 `iap-catalog.generated.md` 完全一致；增档后需新建 **xx17–xx19**（相对旧 17 档包）。
