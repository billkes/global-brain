---
name: check-h5-shell-iap-bundle
description: >-
  带壳 H5 产包后加工 **编组 C（#7+#8 一体）**：禁本地 StoreKit + IAP catalog/loader；
  Bridge Plaza 测购固定 productId **311400**。建议同轮 commit。
---

# 编组 C · IAP 壳侧（#7 #8）

> **#8 含在本编组内，禁止单独加工。**

## 编组目标（一次走完）

| 子项 | 原 # | 产出 |
|------|------|------|
| 禁本地 StoreKit | 7 | 无 `.storekit` / 无 Scheme 绑定 |
| IAP 商品与 loading | 8 | `#/store` 对齐 catalog；**`#/plaza` 测购固定 311400** |

---

## #7 · 禁本地 StoreKit

### 检测

```bash
cd h5-shell-pipeline
./run.sh h5-post <工作区>
find <工作区> -name '*.storekit' ! -path '*/build/*'
rg 'StoreKitConfigurationFileReference|\.storekit' <工作区> --glob '*.{pbxproj,xcscheme}'
```

| 检查 | ❌ | ✅ |
|------|----|----|
| 本地配置 | 存在 .storekit 或 pbxproj 引用 | 均无 |

### 修复

```bash
./run.sh h5-post <工作区> --fix
```

---

## #8 · IAP 商品与 loading

> 映射 A#7 · 《H5壳IAP协议》 · 《H5壳广场页规范.md》Bridge Plaza 测购。

### 8a · 商店 `#/store`（catalog 真源）

```bash
rg '324001|32408' <工作区> --glob '*.{ts,vue,m,swift,dart}'
rg 'productId' <工作区>/h5/src/views/*Store*.vue 2>/dev/null
head -40 <工作区>/iap-catalog.generated.md
```

| 检查 | ❌ | ✅ |
|------|----|----|
| 商店 SKU | legacy ID / 与 catalog 不符 | 以 `iap-catalog.generated.md` + CSV 首个商品Code 为准 |
| 取消购买 | 弹失败 / loader 不关 | 静默关 loader |

### 8b · Bridge Plaza 测购（**固定 311400**）

> **硬性规范**：Screen Inventory 含 `#/plaza` 时，`PlazaView` 的 `purchase` **必须** `{ productId: '311400' }`（或常量 `PLAZA_TEST_PURCHASE_PRODUCT_ID = '311400'`）。  
> **禁止**用 catalog SKU（如 `Heat00`）或其它 legacy ID 替代。  
> `311400` **仅允许**出现在 `PlazaView`；`#/store` 与其它业务页禁止。

| 场景 | productId |
|------|-----------|
| `#/plaza` → purchase 按钮 | **`311400`**（QA 测购，Connect/沙箱联调用） |
| `#/store` 金币商店 | catalog 内 SKU（如 `Heat00`–`Heat18`） |

检测（与 `dev.h5.gate` 同源）：

```bash
rg "PLAZA_TEST_PURCHASE_PRODUCT_ID\s*=\s*'311400'|productId:\s*'311400'" \
  <工作区>/h5/src/views/PlazaView.vue
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_plaza_purchase import collect_h5_plaza_purchase_violations
for i in collect_h5_plaza_purchase_violations(Path('<工作区>')):
    print(i)
"
```

| 检查 | ❌ | ✅ |
|------|----|----|
| Plaza 测购 | `Heat00` / catalog SKU / 缺 productId | **`311400`** |
| 311400 泄漏 | `#/store` 或其它页含 311400 | 仅 `PlazaView` |

修复：

- 跑流水线 `sync_h5_plaza_scaffold`（`dev.h5.build` 自动）或手工改 `PlazaView.vue`
- 模板：`h5-shell-pipeline/data/static/templates/h5_vite/pages/plaza.vue.tpl`

深读：[[2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL]] · `h5-shell-pipeline/docs/H5壳广场页规范.md`

---

## 提交信息（整组一条）

```
fix(iap): StoreKit 清理 + catalog 对齐 + Plaza 测购 311400

- 删除 *.storekit 与 Scheme 绑定
- #/store 商品 ID 来自 iap-catalog；取消购买静默关 loader
- PlazaView purchase 固定 productId 311400（非 catalog SKU）
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
