# cursor-ios-batch 已产包修正流程

> 适用：**Phase 6/7 已完成**、已落 `output/`，发现台账重复或 IAP/名称冲突，**不宜整包重跑**时。

---

## 1. 两类常见修正

| 类型 | 典型原因 | 示例（87-0629） |
|------|----------|-----------------|
| **仅 IAP 前缀重复** | `首个商品Code` 与历史包撞车 | Annioo：`Bloom00`→`Year00` |
| **应用名/副标题重复** | 主名或「副标题1 & 副标题2」与产 A 总库 / 他批撞车 | Reselio→**Quotoo**（`Neat & Mark` 与 Floroo/Kodry 重复；`-elio` 近 Nelio） |

查重参考：

- 飞书 Bitable「产A任务·准备工作看」（`batch feishu prod-a check` / `batch/prod_a_registry.py` 在线拉取）
- `data/registry/contentpack-registry.json`
- 根目录 `task.csv` 同批行

---

## 2. 标准两步法（用户审核闸门）

### Step 1 — 只改 task（等人审）

改根目录 **`task.csv`** 对应行：

- 应用主名称、全称、仓库地址、首个商品Code、中文主题等

**不改** `output/`、不改代码。用户确认名称后再 Step 2。

### Step 2 — 改已产包 + Git

顺序建议：

1. **改代码**：IAP productId、显示名、协议/产品 MD 内品牌名、`Info.plist`、`pubspec.yaml` assets 路径  
2. **改 lib 包目录名**（如 `flryk_reselio`→`flryk_quotoo`）及 import  
3. **改目录名**：`{Old}-Flutter/{Old}` → `{New}-Flutter/{New}`  
4. **更新** `data/registry/contentpack-registry.json` 中 `name`（若在 A-Crush 仓内）  
5. **Git**：各 Flutter 仓 commit + push；用户在 Codeup **改远端仓库名/路径** 或新建仓库  

IAP 仅改前缀时：改 `*iap*product*.dart`、`iap-catalog.generated.md`、`功能文档.md` IAP 表即可，不必改名。

---

## 3. IAP 重复修正清单

- [ ] `task.csv` 对应行「首个商品Code」
- [ ] `lib/**` 内全部 `Tier00`→`Quote00` 类 **17/20 档** productId
- [ ] `iap-catalog.generated.md`、`功能文档.md`
- [ ] ASC 用新 ID 建商品，勿再用旧前缀

---

## 4. 整包改名清单（Quotoo 范例）

- [ ] task 台账（Step 1）
- [ ] 品牌字符串：`Reselio`→`Quotoo`，`Neat & Mark`→`Swift & Tally`
- [ ] 法律/产品 MD 文件名：`Quotoo - Swift & Tally.md`、`Quotoo Privacy Agreement.md` 等
- [ ] `pubspec.yaml` `name:`、`assets` 协议路径
- [ ] iOS `Info.plist`、必要时 `PRODUCT_BUNDLE_IDENTIFIER`
- [ ] `lib/flryk_quotoo/` 目录重命名
- [ ] 目录 `Quotoo-Flutter/Quotoo/`
- [ ] CSV 仓库 URL → `Quotoo-Flutter.git`
- [ ] `contentpack-registry.json` → `"name": "Quotoo"`

**保留**：功能 Tab 名、业务域词汇（如 Tier Weft、Calm Mark）若无品牌冲突可不动。

---

## 5. 踩坑

| 现象 | 处理 |
|------|------|
| `git push` 未知仓库路径 | Codeup 先建 `linlin/{App}-Flutter` 或用户改远端后再推 |
| `python3 -m batch.iap_catalog` 缺 yaml | 装 `pyyaml` 或 importlib 直载 `iap_catalog.py` |
| 会话摘要未进第二大脑 | 任务结束 Agent 须主动写 `global-brain`；见 `cursor-ios-batch项目地图.md` §7 |
| 改 IAP 误加 hot/bigDeal | 以运营表格为准；无标签列则 JSON/Dart/文档 tags 全空 |

---

## 6. 项目内详细手册

- Git：`cursor-ios-batch/docs/commands/Git仓库操作命令.md`
- 命名：`docs/commands/应用名生成提示词.md`
- 商品 Code：`docs/commands/商品Code生成提示词.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
