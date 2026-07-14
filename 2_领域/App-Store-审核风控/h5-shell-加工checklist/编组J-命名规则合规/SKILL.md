---
name: check-h5-shell-naming-rules
description: >-
  带壳 H5 产包后加工 **编组 J（一体）**：编程风格台账 · libLayout/assetLayout ·
  Native 壳目录命名（Bridge → {prefix}_shell）· architectureFolders 锁定 · 禁语义路径。
  触发词：「命名规则」「编程风格」「Bridge 目录」「编组 J」。
---

# 编组 J · 命名规则合规

> **本编组子项禁止拆成多次 commit。**  
> 适用：`h5_swift_shell`（Swift WKWebView 壳）；`h5_oc_shell` 为扁平结构，无 `Bridge/` 子目录。

## 编组目标（一次扫完）

| 子项 | 要点 |
|------|------|
| **编程风格台账** | `programmingStyle` 在登记 / 代码组合 / 维度锁 / 资源布局 **一致** |
| **dim-6 libLayout** | 与 CSV 编程风格人设矩阵一致（见下表） |
| **dim-7 assetLayout** | `h5VaultLayout` / `assetLayout` 与编程风格一致 |
| **h5VaultPattern** | 由 assetLayout 推导（如 `assets_prefix_surfaces_glyphs` → `h5_modular_svg`） |
| **Bridge 目录** | 非标准 persona **禁止** `Bridge/`；须为 `{prefix}_shell/` |
| **架构 role 目录** | 仅用 `architectureFolders.*.folderBasename` 锁定名 |
| **禁语义路径** | 无 `Modules/`、`WebContent/`、`{prefix}_models/` 等 |

## 编程风格矩阵（7 人设）

| 编程风格 | libLayout (dim-6) | assetLayout (dim-7) | Bridge 目录 |
|----------|-------------------|---------------------|-------------|
| 美国人 | `flat_skin_role` | `assets_images_flat` | `Bridge/` |
| 英国人 | `flat_skin_role_helper` | `assets_media_split` | `Bridge/` |
| 德国人 | `nested_role_leaf` | `assets_prefix_bundled` | `{prefix}_shell/` |
| 法国人 | `dual_hub` | `assets_prefix_surfaces_glyphs` | `{prefix}_shell/` |
| 俄罗斯人 | `single_lane` | `assets_img_flat` | `{prefix}_shell/` |
| 日本人 | `shell_bay` | `assets_prefix_panels_icons` | `{prefix}_shell/` |
| 中国人 | `feature_mod_wrap` | `assets_bundle_prefix` | `Bridge/` |

`dartCodePrefix` → `本包登记信息.json` → `codeAntiCorrelation.dartCodePrefix`。

---

## 一键检测

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.native_shell_naming import (
    collect_native_shell_naming_violations,
    collect_programming_style_sources,
)
ws = Path('output/{AppName}-Swift/{AppName}')
print('=== programmingStyle 台账 ===')
for k, v in collect_programming_style_sources(ws).items():
    print(f'  {k}: {v}')
print('=== violations ===')
for i in collect_native_shell_naming_violations(ws):
    print(i)
"

# 编程风格 + 目录快查
jq -r '.codeAntiCorrelation | \"persona=\(.programmingStyle) prefix=\(.dartCodePrefix)\"' \
  <工作区>/本包登记信息.json
jq -r '\"h5VaultLayout=\(.h5VaultLayout) h5VaultPattern=\(.h5VaultPattern)\"' \
  <工作区>/本包登记信息.json
ls -la <工作区>/ios/{AppName}/ | rg -i 'Bridge|_shell|^[a-z]{4,6}_'
```

---

## 自动修复（兜底）

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{AppName}-Swift/{AppName} --fix
```

`--fix` 仅自动处理 **Bridge → `{prefix}_shell/`** 重命名。  
编程风格台账、architectureFolders 目录名须 Agent/人工按锁定名修正。

`native.check` / `h5-post` 已内置 gate；新包 `ensure_native_shell_scaffold` 会在模板合并后自动重命名 Bridge。

---

## 常见违规

| ❌ | ✅ |
|----|-----|
| 登记 `法国人`，代码组合写 `德国人` | 四处台账 `programmingStyle` 均为 `法国人` |
| 法国人但 `h5VaultLayout=assets_images_flat` | `assets_prefix_surfaces_glyphs` + `h5_modular_svg` |
| `ios/Teavoo/Bridge/`（法国人 + `bthfc`） | `ios/Teavoo/bthfc_shell/` |
| 磁盘 `bthfc_pulse_mesh/`，锁定 `bthfc_ember_nest` | 目录名 = `architectureFolders.folderBasename` |
| 标准 persona 出现 `mocko_shell/` | 保留 `Bridge/` |

---

## 提交信息（整组一条）

```
fix(native): 命名规则合规 — 编程风格台账 + Bridge/架构目录

对齐 programmingStyle libLayout/assetLayout；{prefix}_shell 取代 Bridge/。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 规范：[[h5-shell-pipeline/docs/命名混淆规则]] · [[h5-shell-pipeline/docs/H5壳Swift实现规范]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
