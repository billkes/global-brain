# Reviio — 协议点击跳系统浏览器 + Legal MD 唯一源同步

> 2026-07-20 · 包：Reviio · `h5_swift_shell` · 工作区 `Reviio-Swift` · batch B0717-03（月度习惯复盘 / Habit & Review）

## 结论

1. **协议外链**：Privacy / User Agreement 点击**跳过 `LegalOverlay` 内置正文**，改 Bridge `openExternalUrl` → `UIApplication.shared.open` 打开系统浏览器（Google Docs）。与 Yeario 同款「无中间弹层」形态。
2. **Legal MD 唯一源**：根 `Reviio User Agreement.md` 与 `wykna_legal_bundled.ts` 落后于 ios 副本/Google Doc（标题 `Limitation of Liability` → `Disclaimers and Limitation of Liability`），已三处对齐。

## 链接

| 文档 | URL |
|------|-----|
| Privacy | https://docs.google.com/document/d/1IqUkutnilE2hQ1aHJ8azU99eCWZ4vldxk4HAKxZavSc/view |
| User Agreement | https://docs.google.com/document/d/1cgRtCcumnB68o4OsywP9evsRS4qY3YCJvpSRkDpuswg/view |

## 改动

| 层 | 文件 | 要点 |
|----|------|------|
| Swift | `ios/Reviio/di_bridge_shell_hn/fr_web_bridge_handler_em.swift` | `switch` 新增 `openExternalUrl` → `handleOpenExternalUrl` → `UIApplication.shared.open`；`sendError(id:code:message:)` 三参签名 |
| H5 api | `h5/src/bridge/api.ts` | `openExternalUrl(url)` 封装 |
| H5 stub | `h5/src/bridge/stub.ts` | 浏览器兜底 `window.open(url,'_blank','noopener')` |
| H5 store | `h5/src/store/index.ts` | `openLegal()` 改 `bridge.openExternalUrl(LEGAL_URLS[doc])`，失败降级 `window.open`；顶部新增 `LEGAL_URLS` 常量 |
| 登记 | `本包登记信息.json` | `bridgeCapabilities` +`openExternalUrl` |
| Legal MD | `Reviio User Agreement.md` + `h5/src/legal/wykna_legal_bundled.ts` | 标题同步 `Disclaimers and Limitation of Liability`（Privacy 无差异） |

## 关键点

- Reviio 协议入口**统一 `store.openLegal(doc)`**（WelcomeView + MeView 共用）→ 改 store 一处即全覆盖。
- `LegalOverlay.vue` / `store.state.ui.legalDoc` 保留但不再被触发（恒 null），无需删。
- Legal 无 `sync_h5_legal_bundled.py` 生成物（仓库缺脚本），H5 实际消费 `wykna_legal_bundled.ts`，改 MD 须**手动同步该 ts**。

## 与默认规范冲突（已确认覆盖）

- 包内 `H5-Bridge协议.md` / `h5-vault-compliance.mdc`（编组 D）默认：**Legal 内置弹层展示，禁 openExternalUrl / 外链作协议主路径**。
- 用户明确：**业务先行，流水线规范未及更新，按需求落地即可，不改协议文档**。属主动覆盖，后续流水线补规。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Reviio]]
- 共性：[[2_领域/cursor-ios-batch-流水线/h5-shell-协议外链系统浏览器-pitfalls-20260720]]
- 同款：[[1_项目/h5-shell-pipeline/_sessions/Yeario/h5-shell-pipeline-Yeario-协议外链系统浏览器-20260720]]
