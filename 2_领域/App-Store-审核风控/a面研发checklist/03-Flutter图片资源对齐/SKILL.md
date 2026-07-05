---
name: check-flutter-asset-alignment
description: >-
  A 面研发 check 第 3 步：Agent 主导检测并修复单个 Flutter 工程的图片资源问题。
  路径对齐 + 占位图替换 + manifest 同步；补图用 Agent GenerateImage 逐张生成
  （禁止 cp 同一张占位、禁止 pngquant/optipng/PIL optimize）。脚本仅辅助初筛，
  禁止仅凭 audit_assets.py exit 0 结束。当用户提到「assets 未使用」「图片资源缺失」
  「image_prompts」「占位图 Agent 生成」「资源对齐」时使用。
---

# 03 Flutter 图片资源对齐

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与批次 `flutter_ops.py` / `render_image_prompts_local.py` 的关系：本步在 **代码已落地后** 做磁盘↔引用对齐 **且** 将 uniform 占位替换为 Agent 真图；**不做压缩**（用户自有压缩流程）。

## 执行原则（Agent 必读）

1. **Agent 必须亲自完成**：引用收集 → 判定表 → 修复 → 验收；不得把 Python 脚本输出当作唯一真相。
2. **补图队列 = MISSING ∪ PLACEHOLDER**，不是只有「磁盘无文件」。
3. **`audit_assets.py exit 0` 是必要条件，不是充分条件**；路径对齐 ≠ 占位已替换。
4. **一次只处理一个项目**；多项目时逐个完整跑完 A→B→C 再切下一个。

---

## A. Agent 检测（必做）

### A1. 枚举磁盘 raster

```bash
find <项目>/assets -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.webp' \) \
  ! -path '*/build/*' | sed "s|.*<项目>/||" | sort
```

### A2. 收集代码引用（Agent 读代码，不能只看 rg）

```bash
rg "['\"]assets/[^'\"]+\.(png|jpg|jpeg|webp)['\"]" <项目>/lib <项目>/test --glob '*.dart' -o | sort -u
```

**Agent 还必须读：**

- `*asset*routes*` / `*asset_paths*` / `*asset_vault*` 常量类
- **helper 间接引用**（如 `rvfalCheatSheetForTemplate(id)`、`rvfalOccasionHeaderFor(id)`）
- **同类内 const**（如 `fjsofGrainPath` 在 `build` 里直接用）
- **列表 const**（如 `fjsofTabScenePaths[i]`、`fjsofAllPacks[].fjsofSkinPath`）

`static const String` 仅在定义文件出现、无运行时引用 → **可删资源 + 可删常量**（列表间接引用除外）。

### A3. 对照 manifest

```bash
jq -r '.entries[] | select(.skipped|not) | .path' <项目>/image_prompts.json | sort
jq -r '.assetSlots[].path' <项目>/本包资源布局.json 2>/dev/null | sort
```

### A4. 占位检测（Agent 必做，不可跳过）

对 `image_prompts.json` 中每条 `skipped: false` 的 entry，Agent 判定是否 **PLACEHOLDER**（满足任一即入队重做）：

| 信号 | 说明 |
|------|------|
| 用户明确指出 | 压缩/预览发现仍是占位 |
| MD5 重复 | 多 entry 或同目录多文件 hash 相同（uniform `cp`） |
| manifest 自述 | `image_prompts.md` 含 "uniform PLACEHOLDER" |
| 批次脚本产物 | `render_image_prompts_local.py` 批量复制、未 GenerateImage |
| Agent 目视 | Read 图片为灰块/同图复制（可选 spot-check） |

**辅助脚本（可选，Agent 解读结果）：**

```bash
python3 scripts/audit_assets.py <项目>           # MISSING / UNUSED 初筛
python3 scripts/audit_placeholders.py <项目>     # MD5 重复 + manifest 路径报告
```

### A5. 判定输出（Agent 必须打印）

```
| 类型 | 数量 | 路径示例 |
|------|------|----------|
| 可删 UNUSED | N | ... |
| 路径缺失 MISSING | M | ... |
| 占位需重做 PLACEHOLDER | P | ... |
| manifest 需更新 | 是/否 | ... |
```

**仅当** UNUSED=0、MISSING=0、PLACEHOLDER=0、manifest 已同步 → 可进入修复后的验收；否则必须修复。

---

## B. Agent 修复（必做）

### B1. 删除冗余 PNG

只删 `<项目>/assets/` 下 Agent 确认未引用的文件；**不删** `ios/Runner/Assets.xcassets/`。

### B2. 清理 Dart 孤儿常量

与 B1 同步；勿删列表/ helper 仍间接引用的路径。

### B3. 同步 `image_prompts.json` + `image_prompts.md`

- `entries` 与代码**实际引用**一一对应（含代码扩展路径，不限 6 slot）。
- 每条：`path`、`basename`、`recommendedSize`、`paletteAnchors`、**差异化** `prompt`、`skipped: false`。
- 禁止 Generic 复制句；`image_prompts.md` 注明 **Agent GenerateImage**、**No compression**。

### B4. Agent 生成补图（核心）

对 **MISSING ∪ PLACEHOLDER** 每条 entry：

1. 读 `entry.prompt` + `paletteAnchors`，调用 **GenerateImage**（勿 `cp`、勿 `render_image_prompts_local.py` 除非用户明确要求）。
2. **若磁盘已有占位文件**：Agent 先删除旧文件，或使用 `install_generated.py --force` 覆盖；**不得**因「文件已存在」跳过。
3. 写入 manifest 精确路径：

```bash
python3 scripts/install_generated.py <项目> <GenerateImage输出目录>
# 覆盖已有占位：
python3 scripts/install_generated.py --force <项目> <GenerateImage输出目录>
```

或手动：PIL 转 RGB → 必要时 `resize(1024,1024)` → `save(..., format='PNG', optimize=False)`。

**禁止**：pngquant、optipng、tinypng、`PIL save(..., optimize=True)`。

---

## C. Agent 验收（必做）

Agent 自检清单（**全部**满足才算 ✅）：

- [ ] 判定表：PLACEHOLDER=0、MISSING=0
- [ ] `image_prompts.json` 每条 live entry 均已 Agent 生成（非 uniform 占位）
- [ ] manifest 内 PNG **无不应存在的 MD5 重复**（`audit_placeholders.py` 或 Agent 手算）
- [ ] `audit_assets.py` 无 MISSING/UNUSED
- [ ] Agent spot-check：每个 asset 子目录至少目视 1 张确认非 uniform 占位

```bash
python3 scripts/audit_assets.py <项目>
python3 scripts/audit_placeholders.py <项目>
```

**禁止**：只更新 manifest、只删冗余、只对 MISSING 补图、或仅 audit exit 0 就标通过。

---

## 提交信息

```
fix(assets): 对齐 Flutter 图片资源与代码引用

- 删除未引用 PNG（N 张）
- 清理孤儿 asset 常量（若有）
- 更新 image_prompts.json/md
- Agent 生成/替换占位图 M 张（1024×1024，未压缩）
```

---

## 常见模式

| 模式 | Agent 处理 |
|------|------------|
| audit OK 但仍是占位 | 整批 PLACEHOLDER 队列，强制 GenerateImage + 覆盖 |
| Gloioo 式：部分 MISSING 已补，旧文件仍在 | PLACEHOLDER 独立于 MISSING，须删/覆盖旧图 |
| Sooiva/Fasioo：路径全齐 | 仍须 MD5/用户反馈 → 全量 Agent 补图 |
| install `skip (no source)` | gen 目录缺该 basename，需补生成；**不是**目标已合格 |
| 布局 slot 路径 vs 代码新路径 | 删旧 slot 文件，保留**代码实际引用**路径 + 更新 manifest（以 `lib` 中 `Image.asset` / 常量为准，不以 `本包资源布局.json` slot 为准） |
| **`${surfaceRoot}` 字符串拼接**（Slidoo 类） | 路径在 const 中拼接（如 `'$surfaceRoot/foo.png'`），`audit_assets.py` 静态 rg 抓不到 → 误报 **UNUSED**；Agent 须读 asset 常量类/helper，纳入引用集后再删 |
| **JSON seed 间接引用**（Treloo 类） | `assets/**/*_seed*.json` 内 `coverAsset` / `thumbnailAsset` 等；`audit_assets.py` 不扫 JSON → 误报 UNUSED；Agent 须 rg JSON 字段后再删 |
| **layout slot 占位不在 image_prompts**（Treloo 类） | Phase3 `本包资源布局.json` 的 `assetSlots` 写入条纹 PLACEHOLDER，实现改 Icon/文案/别名路径后 lib 未引用 → 删 PNG + `assetSlots` 置空；**不以 slot 为准** |
| **phase9 通过但磁盘仍有占位** | gate 只验 manifest live；须 Agent 目视 + 删 layout slot 占位 |
| **manifest live ≠ 代码路径**（Petloo 类） | Phase3 slot（tab_scene）在 manifest，实现改 `teqpe_*` 别名 + Icon 欢迎页 → phase9 True 但 **10 张 runtime PNG 同 MD5 占位**；manifest 改指向 `*AssetPaths*` 实际 const，Agent 补图 |
| **Phase10 程序化 + manifest slot 双层占位**（Braoio 类） | gate True + 18 张 runtime MD5 各异但仍为渐变占位；4 条 manifest slot 仍为条纹 PLACEHOLDER；**root_grain 别名路径在 Shell 全局可见**；manifest 从 `本包视觉锁.assetBrief` + `AppEpyConstants` + tutorial JSON 重写 22 条 live，Agent GenerateImage 全量覆盖 |
| 常量已定义但 UI 用 Icon | 删 PNG + 删常量 |
| helper 间接引用 | 读 helper 体，纳入引用集；勿当 UNUSED 删除 |
| `image_prompts` 标 skipped 但代码仍引用 | `skipped: false` 并生成 |

---

## 附加资源

- 路径初筛：[scripts/audit_assets.py](scripts/audit_assets.py)
- 占位初筛：[scripts/audit_placeholders.py](scripts/audit_placeholders.py)
- 安装脚本：[scripts/install_generated.py](scripts/install_generated.py)（支持 `--force`）

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
