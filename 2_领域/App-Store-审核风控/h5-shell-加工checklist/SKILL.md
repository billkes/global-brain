---
name: h5-shell-post-build-checklist
description: >-
  带壳 H5（h5_shell / h5_swift_shell / h5_oc_shell）**产包后**加工用的 20 步 check 流程编排技能。
  **9 编组、同批加工**（A #1+#2+#3+#6 禁止拆开）。流水线占位仅为兜底；加工阶段 AppIcon/Launch 须换视觉锁真图。
  触发词：「H5 壳加工 check」「产包后加工」「带壳 H5 checklist」「h5-post」「编组 A」「默认数据」。
---

# 带壳 H5 产包后加工 Checklist（20 步 · 9 编组）

> **定位**：产包后的**加工 / 收尾**清单。按 **编组** 检测与修复，**禁止拆散同组子项**。  
> 适用：`h5-shell-pipeline` · `pack_type` ∈ `h5_shell` / `h5_flutter_shell` / `h5_swift_shell` / `h5_oc_shell`

## 与 A/B 面 checklist 的分工

| 清单 | 时机 | 目标 |
|------|------|------|
| A 面研发 | Flutter 代码落地后 | 单工程研发质量 |
| B 面合包 | 万法归一 Step 10 后 | A+B 合并提审 |
| **本清单** | **h5-shell 产包后** | **壳 + H5 可运行、登记对齐、合规补齐 → 项目完结** |

---

## 目录结构（9 个技能文件）

| 编组 | 含 # | 技能 |
|------|------|------|
| **A** | **1,2,3,6** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/01-编组A-启动品牌闪屏一体/SKILL]] |
| **B** | **4,5** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/04-编组B-H5入口与部署/SKILL]] |
| **C** | **7,8** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/07-编组C-IAP壳侧/SKILL]] |
| **D** | **9,17** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/09-编组D-H5首屏合规/SKILL]] |
| **I** | **20** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/20-编组I-默认首发数据/SKILL]] |
| **E** | 18 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/18-编组E-H5去风味/SKILL]] |
| **F** | **10–15** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/10-编组F-iOS清单合规/SKILL]] |
| **G** | 16 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/16-编组G-xcodebuild编译/SKILL]] |
| **H** | 19 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/19-编组H-图片体积/SKILL]] |

> 用户说「修 #2 / #6 / #5 / #11」→ 展开为对应 **编组** 技能，不单修子项。

---

## 加工编组规则

| 编组 | 同批规则 |
|------|----------|
| **A** | AppIcon **真图** + Launch **Native 单份** + Veil 时序 + shellReady → **一条 commit** |
| **B** | h5EntryUrl + bundleId 测试包名 + `build:deploy` → 建议一条 commit |
| **C** | 清 StoreKit + catalog/loader + **Plaza 测购 311400** → 建议一条 commit |
| **D** | Legal bundled + **全站禁 demo CTA**（含 Hub Import Demo）→ 建议一条 commit |
| **I** | 默认首发数据 1–3 条 + vault 配图 → 建议一条 commit |
| **E** | H5 去风味（独立） |
| **F** | #10–15 一次扫完 → 建议一条 commit |
| **G** | xcodebuild（A–F 后） |
| **H** | 图片 ≤300KB（**编组 A 真图后必跑**） |

---

## 推荐执行顺序

```
产包兜底（h5-post --fix）→ A → H → B → C → D → I → E → F → G → 写索引模版
```

**`h5-post --fix` 只作兜底**：PLACEHOLDER 水印由编组 A 真资源覆盖。

---

## 项目目录约定

| 占位 | 路径 |
|------|------|
| `<工作区>` | `output/{AppName}-OC/{AppName}/` 等 |
| `<native>` | `<工作区>/{AppName}/` 或 `ios/Runner` |
| `<h5>` | `<工作区>/h5/` |
| `<登记>` | `<工作区>/本包登记信息.json` |

---

## 20 项明细

| # | 项 | 编组 | 类型 | 要点 |
|---|-----|------|------|------|
| 1 | AppIcon 真图 | A | 增量 | **1024×1024** 视觉锁真图；非 PLACEHOLDER |
| 2 | Launch Native | A | 增量 | **1125×2436**；imageset + LaunchScreen；**禁止** `h5/assets/{prefix}_launch/` 副本 |
| 3 | 启动时序 | A | 增量 | Veil 续接 · shellReady 撤 Veil |
| 4 | h5EntryUrl | B | 增量 | bundleId=`test.duckegg.ios` |
| 5 | h5_site | B | 增量 | `npm run build:deploy` |
| 6 | shellReady | A | 增量 | 并入 A |
| 7 | 禁 StoreKit | C | 增量 | 无 .storekit |
| 8 | IAP loading | C | 增量 | catalog 对齐；**Plaza 测购固定 311400** |
| 9 | Legal | D | 复核 | bundled + formatLegalBody |
| 10–15 | iOS 清单 | F | 复核/增量 | 权限 ATS Privacy 版本 DEBUG 敏感字符 |
| 16 | xcodebuild | G | 复核 | 模拟器 build |
| 17 | 禁 demo CTA | D | 增量 | 全 views；禁 Import Demo / loadDemo 等 |
| 18 | 去风味 | E | 增量 | deflavor gate |
| 19 | 图片体积 | H | 增量 | ≤300KB；A 之后 |
| 20 | 默认首发数据 | I | 增量 | 主 Tab 1–3 条；静默 bootstrap；配图 GenerateImage |

---

## 自动化入口

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{AppName}-OC/{AppName} --fix --sync-dev-url
cd output/.../h5 && npm run build:deploy
# 按编组 A–I 加工（见各主编 SKILL）

# 编组 I gate（dev.h5.gate / h5-post 已内置）
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_default_seed import collect_h5_default_seed_violations
for i in collect_h5_default_seed_violations(Path('output/{AppName}-OC/{AppName}')):
    print(i)
"
./run.sh h5-post output/{AppName}-OC/{AppName}
```

---

## 执行流程

### 阶段 0：检测

按编组输出汇总表（**编组 A 只占一行**）：

```
| 编组 | 含 # | 状态 |
|------|------|------|
| A 启动品牌闪屏 | 1,2,3,6 | ✅/❌ |
| B H5 入口部署 | 4,5 | … |
| … | … | … |
```

**「请告诉我要加工哪几个编组（A–I），或写 20 步编号（会自动展开为编组）。」**

### 阶段 1：修复

- 各编组按 **主编 SKILL** 执行；同组 **一条 commit**（A 强制）
- 编组 A 完成后跑编组 H

### 阶段 2：完结

全编组 ✅ + 冷启动无黑屏 + Git 已推 → [[H5壳加工索引模版]]

---

## 回复风格

- 最简：编组表 + 命令 + 一句结论
- **禁止**单独修复某 # 而不跑其所属编组（如 #2/#6 须跑编组 A）
- bundleId 固定 `test.duckegg.ios`（编组 B）

## 导航

- 索引模版：[[H5壳加工索引模版]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
