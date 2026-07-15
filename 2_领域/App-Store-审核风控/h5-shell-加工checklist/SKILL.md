---
name: h5-shell-post-build-checklist
description: >-
  带壳 H5（h5_shell / h5_swift_shell / h5_oc_shell）**产包后**加工用的 **12 编组** check 流程编排技能。
  **同批加工**（编组 A 禁止拆开）。流水线占位仅为兜底；加工阶段 AppIcon/Launch 须换视觉锁真图。
  触发词：「H5 壳加工 check」「产包后加工」「带壳 H5 checklist」「h5-post」「编组 A」「默认数据」。
---

# 带壳 H5 产包后加工 Checklist（12 编组）

> **定位**：产包后的**加工 / 收尾**清单。按 **编组** 检测与修复，**禁止拆散同组子项**。  
> 适用：`h5-shell-pipeline` · `pack_type` ∈ `h5_shell` / `h5_flutter_shell` / `h5_swift_shell` / `h5_oc_shell`

## 与 A/B 面 checklist 的分工

| 清单 | 时机 | 目标 |
|------|------|------|
| A 面研发 | Flutter 代码落地后 | 单工程研发质量 |
| B 面合包 | 万法归一 Step 10 后 | A+B 合并提审 |
| **本清单** | **h5-shell 产包后** | **壳 + H5 可运行、登记对齐、合规补齐 → 项目完结** |

---

## 目录结构（12 个技能文件）

| 编组 | 技能 |
|------|------|
| **A** 启动品牌闪屏 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]] |
| **B** H5 入口部署 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]] |
| **L** 视觉锁合规 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组L-视觉锁合规/SKILL]] |
| **C** IAP 壳侧 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组C-IAP壳侧/SKILL]] |
| **D** H5 首屏合规 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组D-H5首屏合规/SKILL]] |
| **I** 默认首发数据 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]] |
| **E** H5 去风味 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组E-H5去风味/SKILL]] |
| **F** iOS 清单合规 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组F-iOS清单合规/SKILL]] |
| **G** xcodebuild 编译 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组G-xcodebuild编译/SKILL]] |
| **H** 图片体积 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组H-图片体积/SKILL]] |
| **J** 命名规则合规 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组J-命名规则合规/SKILL]] |
| **K** ⚠️ WKWebView 真机性能 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]] · 事故：[[h5-shell-事故报告-Rolioo-WKWebView性能-20260714]] |

---

## 加工编组规则

| 编组 | 同批规则 |
|------|----------|
| **A** | AppIcon **真图** + Launch **启动图真图** + Veil 时序 + shellReady → **一条 commit** |
| **B** | h5EntryUrl **Native 硬编码** + bundleId 测试包名 + `build:deploy` + **LAN ATS / dev URL 同步** + **CDN prod 真机冷启动** → 建议一条 commit |
| **L** | **视觉锁 token / ambient / 预览结构** 与 `本包视觉锁.json` 一致 → `./run.sh h5-post` 无 `visual:` → 建议一条 commit |
| **C** | 清 StoreKit + catalog/loader + **Plaza 测购 311400** → 建议一条 commit |
| **D** | Legal bundled + **Legal 弹窗/路由二选一** + **全站禁 demo CTA**（含 Hub Import Demo）→ 建议一条 commit |
| **I** | 默认首发数据 1–3 条 + SeedBundle 配图 + **`photos/seed` / data URL 展示链** → 建议一条 commit |
| **E** | H5 去风味 + **自定义音频 / z-index 层叠**（独立） |
| **F** | 六项子项 + **ATS 局域网 + Associated Domains entitlements** + **Manual Signing**（禁 Automatic）一次扫完 → 建议一条 commit |
| **G** | xcodebuild（A–F 后） |
| **H** | 图片 ≤300KB（**编组 A 真图后必跑**） |
| **J** | Native `Bridge/` → `{prefix}_shell/` + 编程风格台账 + architectureFolders 对齐 → 建议一条 commit |
| **K** | ⚠️ **WKWebView 真机性能**（Tab/子页/层叠/发烫）→ **真机 K1–K6 必勾选** · 见事故报告 |

---

## 推荐执行顺序

```
产包兜底（h5-post --fix）→ A → H → B → L → C → D → I → J → K → E → F → G → 写索引模版
```

> **编组 L**：编组 B `build:deploy` 后跑；`h5-post` 自动输出 `visual:` 违规。  
> **编组 K**：编组 B CDN 真机可进 Hub 后跑；**模拟器 Tab 流畅不算过关**。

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

## 编组明细

| 编组 | 类型 | 要点 |
|------|------|------|
| **A** | 增量 | AppIcon 真图 **1024×1024** · Launch 启动图真图 **1125×2436** · Veil 时序 · shellReady |
| **B** | 增量 | h5EntryUrl **硬编码** · **`--sync-dev-url`（LAN+ATS，勿 --fix 盖真图）** · `bundleId=test.duckegg.ios` · `build:deploy` · **CDN prod 真机冷启动** |
| **L** | 复核/增量 | **视觉锁** · CSS `--{prefix}-primary/bg` · ambientCanvas · 字体 · preview 保真 · **`h5-post` → `visual:`** |
| **C** | 增量 | 禁 StoreKit · catalog 对齐 · **Plaza 测购固定 311400** |
| **D** | 复核/增量 | Legal bundled · Legal 弹窗/路由互斥 · 全站禁 demo CTA |
| **E** | 增量 | deflavor gate · **全站滚动区禁可见滚动条** · **禁 audio controls · media z-index** |
| **F** | 复核/增量 | 权限 · **ATS 局域网 + Associated Domains** · PrivacyInfo · 版本 · DEBUG · 敏感字符 · **Manual Signing** |
| **G** | 复核 | 模拟器 xcodebuild · **真机 Tab/子页/选图层叠** |
| **H** | 增量 | 图片 ≤300KB；编组 A 之后 |
| **I** | 增量 | 主 Tab 1–3 条静默 bootstrap · SeedBundle 配图 · **`photos/seed` + resolvePhotoDisplayUrl(data URL)** · 详情 memory 大图 |
| **J** | 复核/增量 | Native `Bridge/` → `{prefix}_shell/` · 编程风格台账 · architectureFolders 锁定目录 |
| **K** | ⚠️ **真机必做** | Tab keep-alive · App 缓存 TabLayout · ambient 静化 · z-index · **K1–K6 路径** · 事故报告 |

---

## 自动化入口

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{AppName}-OC/{AppName} --fix          # 产包兜底占位（编组 A 后慎用 --fix）
./run.sh h5-post output/{AppName}-Swift/{AppName} --sync-dev-url  # 仅 LAN IP + ATS
./run.sh h5-post output/{AppName}-Swift/{AppName}              # 含编组 L 视觉锁 gate（visual: 前缀）
cd output/.../h5 && npm run build:deploy
# 按编组 A–L 加工（见各主编 SKILL）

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
| 编组 | 状态 |
|------|------|
| A 启动品牌闪屏 | ✅/❌ |
| B H5 入口部署 | … |
| L 视觉锁合规 | … |
| … | … |
```

**「请告诉我要加工哪几个编组（A–L）。」**

### 阶段 1：修复

- 各编组按 **主编 SKILL** 执行；同组 **一条 commit**（A 强制）
- 编组 A 完成后跑编组 H

### 阶段 2：完结

全编组 ✅ + 冷启动无黑屏 + Git 已推 → [[H5壳加工索引模版]]

---

## 回复风格

- 最简：编组表 + 命令 + 一句结论
- **禁止**单独修复编组内某一子项而不跑整组（如 Launch / shellReady 须跑编组 A）
- bundleId 固定 `test.duckegg.ios`（编组 B）

## 导航

- 索引模版：[[H5壳加工索引模版]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
