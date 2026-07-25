# Paiooi Settle-in 日期页 · Report 美化 · demo_mock 灌数

| 项 | 说明 |
|----|------|
| **批次** | 87-0703-0705 活跃包 Paiooi（`task.csv` + `output/Paiooi-Flutter`） |
| **范围** | Settle-in Target Date 功能+UI；Report Concern 美化；`demo_mock` 脚手架与模拟器灌数 |

## 1. Settle-in Target Date

| 问题 | 处理 |
|------|------|
| 日期设置无效果 | `StoreConnector.onInitialBuild` 赋值 `_piaiiDraftii` 未 `setState` → 重进页仍显示 Not set |
| 未选日期可 Save | 保存前校验；无变更时禁用按钮；空提交 SnackBar |
| 对比度 | 卡片改实色 `surface` 底；说明/倒计时用 `onSurface` / `onSecondaryContainer`；`outline` 弃用于正文 |
| 全局按钮 | `PiaiiPrimaryiiButton` 浅色模式改 `onPrimary` 白字（`piaii_shared_glyphs.dart`） |
| CalmDesk | 菜单副标题显示已保存 `piaiiGlobaliiSettleDate` |

**文件**：`piaii_settle_date_layer.dart`、`piaii_calm_desk_layer.dart`、`piaii_shared_glyphs.dart`

## 2. Report Concern 美化

- 说明/输入/隐私说明 → `PiaiiSquircleiiCard` 实底，避免几何背景干扰
- 全宽底栏 Send（`crossAxisAlignment: stretch`）+ 字符计数 + 发送中 loading
- 成功页：绿色圆形图标 + 全宽 Done
- 底栏 `viewInsets.bottom` 随键盘上移（若与 [[cursor-ios-batch-Paiooi-report-keyboard-overflow-20260706]] 双算 inset 复现 overflow，去掉 footer 的 viewInsets 仅留 `SafeArea`）

**文件**：`piaii_report_layer.dart`

## 3. demo_mock

| 项 | 值 |
|----|-----|
| 路径 | `Paiooi/demo_mock/` |
| vault | 4 readings + 4 daily checks（`room_readings_v1` / `daily_checks_v1` prefs JSON 串） |
| 媒体 | 4× meter 占位 PNG（ERROR BUILD 水印） |
| prefs | `welcomeAccepted` · `coin_balance: 25` · `free_remaining_v1: 2` · `global_settle_in_date_v1: 2026-10-04` |
| 脚本 | canonical `import_demo.py` / `generate_media.py` / `audit_demo_mock.py` |
| 验证 | `audit_demo_mock.py` exit 0；UDID `78E6A252-8692-423B-BFCC-FA9237C779CE` clear + import 成功 |

**标准流程**：

```bash
cd Paiooi/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动
```

## 关联

- demo_mock 规范：[[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
- flutter_redux `onInitialBuild` 须 `setState` 才能刷新本地 draft 状态

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
