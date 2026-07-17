# Flutter 内购独立仓 — 协议链接事后传播

> **定位**：**事后**运维流程，**不是** A 面 checklist 第 4 步的正常提花。  
> **适用**：`*-Flutter` **已 push 到 Codeup**、且远程**已存在** `feature|release/ios_1.0.0内购` 与 `【LanLin_…】/ios_1.1.0*` 分支之后，用户再给新协议 URL、要把变更**传播到各 release 线**。  
> **不适用**：cursor-ios-batch 批次内首次填链（那时通常只有 `master` / 单 feature，**没有** LanLin 分支）→ 走 [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]。  
> **WebView 闪退**：URL 正确仍崩 → [[Flutter-legal-webview-pitfalls]]。

---

## 与「正常提花协议链接」的区别

| 维度 | 正常提花（04 协议链接 / 批次 Phase） | 本文（事后传播） |
|------|--------------------------------------|------------------|
| **时机** | A 面研发 check、首次上架前 | 独立仓已有多条 release 线，**换链**或补链 |
| **仓库** | 多在 `A-Crush/cursor-ios-batch/output/<包>/` 或单分支 Flutter 工程 | `~/Desktop/projects/<App>-Flutter` 独立 Git 仓 |
| **分支** | 通常 `master` 或当前开发分支；**尚无** LanLin 命名空间 | 必有 `feature/ios_1.0.0内购`、`release/ios_1.0.0内购`、`【LanLin_…】/feature|release/ios_1.1.0*` |
| **Git 操作** | 改常量 + 产品 MD + commit（可选 push 一条线） | 同上 **+ 固定三链 merge** 到 4 个分支 |
| **冲突策略** | 一般无跨分支合并 | 冲突时 **只要协议文件**（见下文） |
| **检测脚本** | `audit_legal_urls.py` 为主 | 脚本可选；以四分支 `git show` 核对 doc id 为准 |

**判断用哪条**：`git branch -a` 若**看不到** `release/ios_1.0.0内购` 或 `【LanLin_…】/ios_1.1.0*` → **只用 04 SKILL，不要跑本文 merge**。

---

## 触发条件

用户在独立仓消息中给出两条 URL，例如：

```
隐私协议：https://docs.google.com/document/d/…/edit?usp=sharing
用户协议：https://docs.google.com/document/d/…/edit?usp=sharing
```

或明确要求「替换协议链接并合并 release / LanLin 分支」。

**前置**：`git fetch origin` 确认远程分支已存在；一次只处理一个 `*-Flutter` 仓。

---

## 分支拓扑（事后仓固定规律）

各包 **LanLin 前缀不同**（Stage 名随厂包变），**相对路径一致**：

```
feature/ios_1.0.0内购          ← ① 在此提交协议变更（唯一源）
        │
        ├─ merge ─→ release/ios_1.0.0内购
        │
        └─ merge ─→ 【LanLin_…】/feature/ios_1.1.0_rename
                           │
                           └─ merge ─→ 【LanLin_…】/release/ios_1.1.0
```

| 步骤 | 检出（目标） | 合并来源 | 禁止 |
|------|--------------|----------|------|
| 1 | `release/ios_1.0.0内购` | `feature/ios_1.0.0内购` | — |
| 2 | `【LanLin_…】/feature/ios_1.1.0_rename` | `feature/ios_1.0.0内购` | 合 `release/ios_1.0.0内购` |
| 3 | `【LanLin_…】/release/ios_1.1.0` | `【LanLin_…】/feature/ios_1.1.0_rename` | 合 feature 1.0.0 |

**LanLin 前缀示例**（以 `git branch -a` 为准）：

| 项目 | 远程前缀 |
|------|----------|
| Knitio / Passoo | `【LanLin_Web_Swift_P_Stage_16.3】` |
| Ordiio | `【LanLin_Web_Pro_Swift_A_Stage_1.1】` |
| Fanioo | `【LanLin_Web_Eva_Swift_A_Stage_1.1】` |
| Runioy | `【LanLin_Web_OC_R_Stage_18.4】` |

---

## Step A：改协议真源（与 04 重叠部分）

文件定位与 URL 写法同 [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]「修复」节，摘要：

```bash
cd /path/to/<App>-Flutter
find . -path '*/lib/*' \( -iname '*legal*url*' -o -iname '*legal_urls*' \)
rg -n 'Privacy Agreement|User Agreement' <项目>/*.md
```

| 必改 | 说明 |
|------|------|
| `*legal*url*.dart` | 隐私 + 用户协议各一条 HTTPS |
| `{主名字} - *.md` | 产品文档两行 URL |
| legal test（如有） | 旧域断言（如 `kdocs.cn`）→ 新域 |

Google Docs：`/edit?usp=sharing` → 写入 **`/view`**。

---

## Step B：仅在 `feature/ios_1.0.0内购` 提交

```bash
git checkout feature/ios_1.0.0内购
git add <协议相关文件>
git commit -m "替换协议链接"
```

> 本地 commit 未 push 时，merge 必须用 **本地** `feature/ios_1.0.0内购`；只合 `origin/feature` 可能 Already up to date。

---

## Step C：三链 merge（事后专有）

```bash
LANLIN='【LanLin_Web_…】'   # git branch -a 复制

git checkout -B release/ios_1.0.0内购 origin/release/ios_1.0.0内购
git merge feature/ios_1.0.0内购 -m "Merge branch 'feature/ios_1.0.0内购' into release/ios_1.0.0内购"

git checkout -B "${LANLIN}/feature/ios_1.1.0_rename" "origin/${LANLIN}/feature/ios_1.1.0_rename"
git merge feature/ios_1.0.0内购 -m "Merge branch 'feature/ios_1.0.0内购' into ${LANLIN}/feature/ios_1.1.0_rename"

git checkout -B "${LANLIN}/release/ios_1.1.0" "origin/${LANLIN}/release/ios_1.1.0"
git merge "${LANLIN}/feature/ios_1.1.0_rename" -m "Merge branch '${LANLIN}/feature/ios_1.1.0_rename' into ${LANLIN}/release/ios_1.1.0"
```

四分支验证：

```bash
for b in feature/ios_1.0.0内购 release/ios_1.0.0内购 \
  "${LANLIN}/feature/ios_1.1.0_rename" "${LANLIN}/release/ios_1.1.0"; do
  git show "$b:<项目>/lib/.../legal_urls.dart" | rg 'docs\.google|docs\.qq|kdocs'
done
```

---

## 冲突：只要协议部分

跨 release 线代码已分叉时，合并**仅采纳协议文件**的新 URL，其余冲突保留目标分支（ours）：

- `**/*legal*url*.dart`
- 产品 MD 中 Privacy / User Agreement 两行
- `**/legal_webview*_test.dart`（仅 URL 断言）

```bash
git checkout --theirs -- '<legal_urls.dart>'
git checkout --theirs -- '<产品.md>'
# 非协议文件
git checkout --ours -- '<other>'
git add . && git commit
```

---

## Push

**仅用户明确要求时** push 四条远程分支；默认只报本地四分支已就绪。

---

## 已跑通独立仓（2026-07-17）

| 项目 | legal_urls | 产品 MD |
|------|------------|---------|
| Knitio | `ysklk_skin/ys_legal_urls_lk.dart` | `Knitio - Soft & Loop.md` |
| Passoo | `wnpau_skin/wnpau_wn_legal_urls.dart` | `Passoo - Ready & Visa.md` |
| Ordiio | `maora_shell/maora_legal_urls.dart` | `Ordiio - Space & Order.md` |
| Runioy | `fapon_skin/fapon_merk_legal_urls.dart` | `Runioy - Pace & Form.md` |
| Fanioo | `rtfam_skin/rtfam_legal_urls.dart` | `Fanioo - Style & Lane.md` |

---

## Agent 清单（事后仓专用）

- [ ] `git branch -a` 确认 **存在** ios 内购 + LanLin 分支；否则转 04 SKILL
- [ ] 改 legal_urls + 产品 MD（+ test）
- [ ] 仅 `feature/ios_1.0.0内购` 提交
- [ ] 三链 merge（顺序、来源见上表）
- [ ] 冲突 → 协议 theirs，其余 ours
- [ ] 四分支 doc id 一致
- [ ] 未要求 → 不 push

---

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- **正常提花（批次 / 无多分支）**：[[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]
- WebView 闪退：[[Flutter-legal-webview-pitfalls]]
