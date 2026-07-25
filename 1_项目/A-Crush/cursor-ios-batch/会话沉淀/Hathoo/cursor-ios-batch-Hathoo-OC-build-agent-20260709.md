# Hathoo-OC · Build Agent 全量产包（20260709）

> 包：`Hathoo-OC` · `h5_oc_shell` · prefix `hahv` · 产出 `output/Hathoo-OC/Hathoo/`

## 完成范围

| Part | 状态 | 要点 |
|------|------|------|
| 1 Plan | ✅ | 功能文档 / 视觉蓝图 V2 / 产包计划 / 资源计划 / 登记信息 / 视觉锁 / 协议 / 产品 MD |
| 2 OC Shell | ✅ | WKWebView + `hahv` messageHandler + LaunchVeil + StoreKit + `hahvasset` scheme |
| 3 H5 | ✅ | monolith `h5_site/hahv_entry.htm` + legal bundled + plaza + overlay `/legal` |

## 验收快照

- `verify_pm_ui_plan_outputs` → PASS
- `verify_h5_legal_ui` / `verify_h5_overlay_stack` / `verify_h5_deflavor_baseline` / `verify_h5_welcome_canon` → PASS
- Soft：monolith 含 entry+legal_bundled（预期）；kit bare-tag 软警告

## 实现注意

1. Welcome canon 要求字面 `function renderWelcome()` + 裸 `<li>`（`plain_li` 计数），`U.renderWelcome = function` 不够。
2. history-api 包仍须 overlay stack 叠加 base（`/legal`）。
3. OC 壳读 `register.json`（由 `本包登记信息.json` 复制）；冷启动 `loadRequest(h5EntryUrl)`。
4. 人工门：部署 `h5_site/` → `https://test.darin.beauty/hathoo/` 后切 prod URL。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[2_领域/cursor-ios-batch-流水线/h5-monolith-hard-verify-pitfalls-20260708]]
