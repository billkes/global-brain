# Fanioo demo_mock 演示数据包（2026-07-03）

> 包：`Fanioo-Flutter` · 前缀 `rtfam` · vault **SharedPreferences JSON 串**（`looks_v1`）  
> **状态**：bundle 完整 · **2026-07-03 已 clear + import 模拟器**（iPhone 16 Plus 1）

## 原状

- 无 `demo_mock/` 目录；hukess-start 要求「用 mock 清理和导入」
- Fanioo 有 `user_media/photos` + `looks_v1` prefs 串，符合 #05 演示 mock 适用条件

## 修复 / 脚手架

| 项 | 内容 |
|----|------|
| **looks** | `json/looks.json` **4 条**（Street×2 / Haute×1 / Daily×1） |
| **首条对齐** | NovaStage · Fan meet · Comeback stage 倒计时 · Street Contrast |
| **占位图** | 6 张 ERROR BUILD → `mock_street_idol/closet` · `mock_haute_idol/closet` · `mock_daily_idol` · `mock_concert_idol` |
| **prefs** | `welcomeAccepted: true` · `coin_balance: 25` · `free_remaining_v1: 2` · `export_cooldown_until_v1: 0` · `looks_v1: {{FILE:json/looks.json}}` |
| **bundleId** | `test.duckegg.ios` |
| **脚本** | canonical `import_demo.py` / `generate_media.py` / `audit_demo_mock.py`（含 `flutter.` 前缀 + terminate + cfprefsd） |

## 与 Inkloo 差异

| 项 | Fanioo | Inkloo |
|----|--------|--------|
| vault 存储 | **`looks_v1` prefs JSON 串** | Documents `practice_sheets_v1.json` |
| manifest copy | 仅 **user_media 占位图** | vault 文件 + 媒体 |
| Entity | `RtfamLookRecord.rtfamFromJson`（`lookId` / `styleLane` / `idolPhotoPath` / `countdownTargetAt`） | `UyPracticeSheetPj` |

## 标准流程

```bash
cd Fanioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

## 执行记录（2026-07-03 · clear + import）

| 步骤 | 结果 |
|------|------|
| `generate_media.py` | 6 PNG |
| `audit_demo_mock.py .` | OK |
| `import_demo.py clear --udid 78E6A252-…` | cleared 5 prefs keys |
| `import_demo.py import --udid 78E6A252-…` | 6 copy + 5 prefs keys |

**导入后验收**：

```bash
UDID=78E6A252-8692-423B-BFCC-FA9237C779CE
BUNDLE=test.duckegg.ios
C=$(xcrun simctl get_app_container $UDID $BUNDLE data)
plutil -p "$C/Library/Preferences/$BUNDLE.plist" | rg 'flutter\.'
ls "$C/Documents/user_media/photos/"
python3 -c "import json,plistlib; d=plistlib.load(open('$C/Library/Preferences/$BUNDLE.plist','rb')); print(len(json.loads(d['flutter.looks_v1'])))"
# 期望：flutter.welcomeAccepted / coin_balance / looks_v1 · 6 PNG · 4 looks
```

冷启动后预期：跳过 Welcome · Runway 有 Comeback stage 倒计时 · Vaultline STREET/HAUTE/DAILY 分组 4 条 · Profile 25 coins / free 2。

## 沉淀

- 参考：`2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md`
- 路径：`cursor-ios-batch/output/Fanioo-Flutter/Fanioo/demo_mock/`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
