# h5-shell-pipeline — PM 决定 Screen Inventory · h5_vite gate 治本 · Temioo 跑通

> **日期**：2026-07-13  
> **范围**：流水线跨包（Temioo 为验证包）  
> **仓库**：`h5-shell-pipeline`

---

## 背景

Temioo（`h5_oc_shell`）产包卡在 `plan.gate` / `dev.h5.gate` / `native.check`；并行讨论「必有页面」清单与 Welcome 来源。结论：**取消流水线默认固定页面**，改由 PM 在 `功能文档.md` **Screen Inventory** 唯一决定 H5 路由。

---

## 一、Temioo 治本修复（h5_vite + OC 壳）

### 1. 状态迁移

- `scripts/batch/state.py`：`build.agent=done` 时回填 `skill.*` / `prepare.context` 链，避免断点续跑 skill 步永久 `pending`。

### 2. h5_vite gate 体系

- 新增 `h5_vite_gate.py`、`h5_theme_tokens.py`；扩展 `welcome_canon`、`h5_legal_ui`、`skill_ux_gate`、`sync_h5_legal_bundled` 扫描 Vue/CSS 而非 monolith `renderWelcome()`。
- Vite dev：`vite.config.ts` `host: true`；`lock.dimensions` 同步 LAN `h5EntryUrlDev`。
- Welcome 叠层：AmbientCanvas z-index；主题 `prefers-color-scheme` light/dark。

### 3. native.check（OC）

- 根因：`DEVELOPMENT_TEAM = ;` 损坏 xcodeproj。
- 模板 + `apply.py` sanitize；OC Bridge 扫描接受 `WKURLSchemeTask`。
- Temioo 全流程 14 步完成 ✅。

---

## 二、「必有页面」问答结论（改前状态）

改前 Temioo Inventory 含 15 条 H5 路由（splash/welcome/hub/wizard×4/live/runs/run/export/store/settings/legal/plaza）。流水线硬约束：Welcome canon、Legal UI、Plaza 隐藏、Splash→shellReady。

**已废弃上述「全局必有」策略**（见第三节）。

---

## 三、PM 决定 Screen Inventory（核心政策变更）

### 原则

| 以前 | 现在 |
|------|------|
| Splash / Welcome / Legal / Plaza 等流水线默认必有 | **仅 Screen Inventory 列出的路由 MUST implement** |
| Gate 无条件查 Welcome / Legal / Plaza | **有对应 `#/route` 才查** |
| 视觉蓝图必含 Welcome Gate Canon / IAP Store Layout | **仅当 Inventory 含 `#/welcome` / `#/store`** |

### 仍固定（非「页面」）

- Native：WebView Host、Launch Veil、Network Retry
- H5：Ambient Canvas 背景层；壳 Bridge 基础设施（`shell/webview_host`、`launch_veil`、`bridge_toast`）
- Inventory **写了即 MUST**，禁止 optional / may

### 实现索引

| 模块 | 变更 |
|------|------|
| `scripts/batch/screen_inventory.py` | 解析 Screen Inventory 路由；过滤 blueprint/lock 可选章节 |
| `welcome_canon.py` / `h5_legal_ui.py` / `sync_h5_legal_bundled.py` / `h5_plaza_dev_gate.py` / `h5_bundle_gate.py` | 按 Inventory 条件执行 |
| `pipeline_gates.py` | V2 章节与 `welcomeSpec` 动态过滤 |
| `selection_requirements.py` | `h5_shell_infra` + 按路由触发 `welcome_gate` / `h5_legal_modal` / `h5_plaza` |
| `prompts/h5_shell/phase_pm_ui_plan.txt` 等 | PM 权威表述 |
| `docs/H5壳功能文档深度标准.md` · `H5壳Flutter产品要求.md` | 文档对齐 |

### 新产包行为

- **新批次**：PM Phase 1 自由规划 Screen Inventory，Agent 只实现表内路由。
- **Temioo 等已产包**：Inventory 未改则 gate 行为与改前一致。

---

## 四、遗留 / 未做

- 批次报告「一眼概览」与「全流程完成」文案不一致（cosmetic）。
- Temioo `本包视觉锁.json` 缺 `welcomeSpec`（软警告）。
- Welcome Canon 槽位名 `trustBullets` vs 实现 `Value`（软警告）。

---

## 导航

- 上级：[[索引-流水线]]
- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 关联：[[h5-skill-pages-canonical页面同质化-pitfalls-20260713]] · [[V3-skill准备阶段-pitfalls-20260709]] · [[selection-plan-gate-规范-20260708]]
