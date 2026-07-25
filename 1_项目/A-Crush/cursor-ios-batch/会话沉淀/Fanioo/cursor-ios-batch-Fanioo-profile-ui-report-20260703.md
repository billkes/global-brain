# Fanioo Profile 頁 UI 精修 + Report concern 修復（2026-07-03）

## 對話摘要
Fanioo Profile 三 Tab 之第三頁：美化 **QUICK ACTIONS**、**LEGAL & SUPPORT** 列表；修復 **Report concern** 點擊無效。

## 1. QUICK ACTIONS 美化

**檔案**：`lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_profile_home.dart`

**元件**：`_RtfamQuickActionCard`

| 項 | 做法 |
|----|------|
| 左側強調 | 6px `secondary`（金色）豎條 |
| 圖示 | `RtfamHexFrame` + `Icons.storefront_outlined` |
| 文案 | 標題 Coin Store + 副標 Top up Idolry coins… |
| 容器 | 圓角 12、淺底、細邊框、輕陰影、InkWell 水波 |

## 2. LEGAL & SUPPORT 美化

**元件**：`_RtfamSupportListGroup` + `_RtfamSupportListRow` + `_RtfamSupportListItem`

| 項 | 做法 |
|----|------|
| 左側強調 | 6px `primary`（海軍藍），與 Quick Actions 金色區分 |
| 圖示 | 每列 `RtfamHexFrame` 40pt |
| 分隔 | Divider indent 68 對齊圖示區 |
| 項目 | Terms / Privacy / Report concern（含副標） |

## 3. Report concern 點擊無效

### 現象
Profile → Report concern 點擊無反應（模擬器 / 無 Mail 真機尤甚）。

### 根因
舊邏輯 `mailto:` + `canLaunchUrl` 守衛；iOS 模擬器常 **false** → `launchUrl` 被跳過，**零 UI 回饋**。

### 修復（A 面批次標準 · 范式 C）

| 層 | 檔案 | 職責 |
|----|------|------|
| View | `rtfam_abuse_report_layer.dart` | 舉報表單 + 成功頁 |
| Presenter | `rtfam_abuse_report_handler.dart` | `rtfamSubmitConcern` 假 delay 1.2s |
| Profile 入口 | `rtfam_profile_home.dart` | `_rtfamOpenReport` push layer + `RtfamAppScope.rtfamRewrap` |

**流程**：描述必填（無郵箱欄）→ Send Report / Sending… → **REPORT SENT** 成功頁 → OK pop Profile。

**其它**：
- 移除 `url_launcher`（lib 無其它引用）
- `RtfamLegalUrls.rtfamReportEmail` → `Fanioo@gmail.com`（對齊 User Agreement MD，常量供協議引用，不調 mailto）

### 模組名
`本包登记信息.json` → `reportModuleName: AbuseReportHandler`

## 設計對齊

- 與 Runway 倒數條卡片語言一致：左 accent + HexFrame + 副標
- Report 勿 mailto；見 `Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX

## 驗收

```bash
cd Fanioo && dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_profile_home.dart \
  lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_abuse_report_layer.dart \
  lib/rtfam_fanioo/rtfam_dock_vault/rtfam_mod_dock_vault/rtfam_abuse_report_handler.dart
```

Profile → Report concern → 填寫 → Send → 成功頁 → OK。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
