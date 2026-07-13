---
name: check-h5-shell-deploy-bundle
description: >-
  带壳 H5 产包后加工 **编组 B（#4+#5 一体）**：h5EntryUrl 登记 + 测试包名 + h5_site 部署产物。
  建议同轮检测、同条 commit。触发词：「h5EntryUrl」「h5_site」「编组 B」。
---

# 编组 B · H5 入口与部署（#4 #5）

> **#5 含在本编组内，禁止单独加工。**  
> 路径约定见主 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL|SKILL]]。

## 编组目标（一次走完）

| 子项 | 原 # | 产出 |
|------|------|------|
| h5EntryUrl 登记 | 4 | `本包登记信息.json` / `register.json` URL 对齐；`bundleId=test.duckegg.ios` |
| h5_site 已构建 | 5 | `h5_site/{slug}/index.html` 存在且与 `h5SiteRoot` 一致 |

---

## #4 · h5EntryUrl + 测试包名

> 映射 B#4（**仅 H5 子域**）。勿把 `bundleId` 改成 `com.{app}`。

| 必须 | 禁止 |
|------|------|
| 全阶段 `bundleId` = **`test.duckegg.ios`** | 按应用名写 `com.temioo.*` |
| pbxproj · register · 本包登记信息 三处 bundleId 一致 | 用 B 面「包信息替换」改 Bundle Identifier |

### 检测

```bash
jq '{h5EntryUrl,h5EntryUrlProd,h5EntryUrlDev,h5SiteRoot,appSlug,bundleId}' <工作区>/本包登记信息.json
jq '{h5EntryUrl,h5EntryUrlProd,h5EntryUrlDev,bundleId}' <工作区>/*/register.json 2>/dev/null
rg 'PRODUCT_BUNDLE_IDENTIFIER' <工作区> --glob '**/project.pbxproj'
rg 'h5EntryUrl|loadRequest' <工作区> --glob '*.{m,swift,dart,json}'
```

| 检查 | ❌ | ✅ |
|------|----|----|
| h5 URL | 缺 Prod / register 不一致 | 与 task.csv slug 对齐 |
| bundleId | ≠ test.duckegg.ios | 三处均为测试包名 |
| Release URL | 127.0.0.1 / 局域网 | 登记之生产 HTTPS |

### 修复

```bash
cd h5-shell-pipeline
./run.sh h5-post <工作区> --fix --sync-dev-url
```

- URL：写 `h5EntryUrl*` / `h5SiteRoot`；**不同步 bundleId 为正式包名**
- 包名：任一处非测试包名 → 改回 `test.duckegg.ios`

---

## #5 · h5_site 已构建

### 检测

```bash
jq -r '.h5SiteRoot, .bundleEntryPath, .appSlug' <工作区>/本包登记信息.json
ls <工作区>/h5_site/**/index.html
# monolith 单文件；OC/Swift 禁止 h5_site 携带 vault 栅格
test ! -d <工作区>/h5_site/{slug}/assets
wc -c <工作区>/h5_site/{slug}/index.html
```

| 检查 | ❌ | ✅ |
|------|----|----|
| 部署产物 | 无 index.html | `h5_site/{slug}/index.html` 存在（**仅 monolith**） |
| h5_site 冗余栅格 | `h5_site/**/assets/{prefix}_vault/` 存在 | **禁止**；配图在 Native 包 |
| 源码 only | 未 build:deploy | gate 已通过 |

### 修复

```bash
cd <工作区>/h5
npm ci   # 或 npm install
npm run build:deploy
# 或流水线一步（含 legal/theme 同步）：
# cd h5-shell-pipeline && PYTHONPATH=scripts python3 -c "
# from pathlib import Path; from batch.h5_vite_build import run_h5_vite_build
# ok, issues = run_h5_vite_build(Path('output/{App}-OC/{App}')); print(ok, issues)
# "
```

---

## 提交信息（整组一条）

```
fix(deploy): H5 入口登记与 h5_site 部署对齐

- h5EntryUrl* / h5SiteRoot 与 register 一致；bundleId=test.duckegg.ios
- npm run build:deploy → h5_site/{slug}/index.html
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 参考：[[2_领域/App-Store-审核风控/b面合并checklist/04-生产域名/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
