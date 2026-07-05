---
name: check-prod-domains
description: >-
  B 面合包 check 第 4 步：从 <B面代码> 中的 [PROD] API 注释块收集 app/h5/im/log 4 个生产子域名，
  按固定格式输出给用户人工 check。
  当用户提到「生产域名 check」「app/h5/im/log」「[PROD] API」时使用。
---

# 04 生产域名 (app/h5/im/log)

> 路径约定见主 `SKILL.md`。  
> **跑完 run 后定位**：Step 4 包信息替换写入域名；Step 8 加密后 **rg `https://` 常 0 命中**。本步用 **Step 4 git 基线 + `[PROD]` 注释**，输出 4 子域供人工对 Excel/后台。

## 检测

### Step 1: 扫描 [PROD] API / Domain 行

```bash
rg '\[PROD\]' <B面代码> --glob '*.{swift,m,h}'
```

每个 `// [PROD] API:` / `// [PROD] App Domain` 等注释块标识一项配置；Step 8 后 URL 字面量常不可见，靠 Step 2b。

### Step 2: 找 4 个完整生产 URL

兜底搜索（合并后通常带 4 个不同 host 子域）：

```bash
rg -oh 'https?://[a-z0-9.-]+\.[a-z]{2,}(/\S*)?' <B面代码> --glob '*.{swift,m,h}' | sort -u
```

或在 PROD 配置常量定义处（如 `bootstrapLinks` / `boot_urls` / `ko_bootstrap` 残留）找 4 个 URL。

### Step 2b: 字符串加密后从 git 基线读取（**Step 2 无 https 命中时必做**）

Step 8 字符串加密后，当前树里 `rg 'https?://'` 往往 **0 命中**，但 `[PROD]` 注释块仍在。

```bash
cd <合并>
git log --oneline | rg "Step 4|包信息替换"   # 记 commit，如 bb8d5ab
git grep -i 'peakrise\|bliss\|bigegg\.work\|\[PROD\].*Domain' <基准commit> -- '*.swift' | head -20
git show <基准commit>:<合并相对路径>/ios/Runner/<A面名>/Core/KoData.swift | rg -i 'url_app|url_appWeb|imRaw|logRaw|\[PROD\]'
```

- 基准 commit 上 URL 多为明文（Quotoo 2026-06-29：`bb8d5ab` → `uplink-deck` / `renderskin` / `yell-gate` / `scrivan.peakrisejuice.xyz`）。
- 输出 Step 4 固定格式后仍须**用户核对**是否与后台下发一致；git 基线 ≠ 业务最终标准。

### Step 3: 按用途归类

| 类型 | 特征 |
|------|------|
| app  | API 接口，路径含 `/api/`、`/v1/`、`/config/`，子域常用 `trail`、`flux`、`api` 等 |
| h5   | 网页/H5，子域常用 `nestui`、`flasher`、`h5`、`web` |
| im   | 即时通讯/socket，子域常用 `stream`、`imstack`、`im`、`chat` |
| log  | 日志/埋点，子域常用 `logark`、`chronix`、`log`、`track` |

> 不确定时，参考用户给的固定样例（`trail/nestui/stream/logark.blisslight.uno`、`flux/flasher/imstack/chronix.blissbreeze.fun`）的子域含义类推。

### Step 4: 按固定格式输出给用户

```
正式域名：顺序 app/h5/im/log
<app 子域>
<h5 子域>
<im 子域>
<log 子域>
```

**让用户 check 是否与公司发的标准生产域名一致**，不擅自判定。

## 修复

用户指出不一致 → 用户提供正确的 4 个 URL → 在 `<B面代码>` 中对应 `// [PROD]` 行（或 `boot_urls` 常量定义）替换 host，保持参数/调用形式不变。

## 提交信息

```
fix(config): 校正生产域名 app/h5/im/log

按 A 面规范替换：
- app: <old> → <new>
- h5:  <old> → <new>
- im:  <old> → <new>
- log: <old> → <new>
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
