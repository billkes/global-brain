# Fanioo Report concern mailto 無效修復（2026-07-03）

> 完整對話（含 Profile 雙列表美化）見同目錄 `cursor-ios-batch-Fanioo-profile-ui-report-20260703.md`。

## 現象
Profile → Report concern 點擊無反應（模擬器 / 無 Mail 真機尤甚）。

## 根因
`canLaunchUrl(mailto:)` 在 iOS 模擬器常 **false** → `launchUrl` 被跳過，**無任何 UI 回饋**。

## 修復（A 面批次標準）
- 勿 Profile 直跳 `mailto`；改 push **`RtfamAbuseReportLayer`**
- **`RtfamAbuseReportHandler`**：`Future.delayed(1.2s)` 假提交
- 表單：描述必填、無郵箱欄；Sending… → **Report sent** 成功頁 → pop
- 移除未使用的 `url_launcher`
- `rtfamReportEmail` 對齊協議 MD：`Fanioo@gmail.com`（常量供協議引用，不調 mailto）

## 參考
`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
