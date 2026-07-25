# Inkloo demo_mock 演示数据包（2026-07-02）

> 包：`Inkloo-Flutter` · 前缀 `uy` · vault **Documents JSON 文件**（非 prefs 串）  
> 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md`  
> **状态**：bundle 完整 · **2026-07-02 已 clear + import 模拟器**（iPhone 16 Plus 1）

## 原状

- Phase 8 仅脚手架：`manifest.json` 空 `copy`/`placeholders`，无 `json/*.json`
- `media/user_media/photos/` 未跑 `generate_media.py` 时为空，import 会报缺源文件

## 修复

| 项 | 内容 |
|----|------|
| **practice sheets** | `json/practice_sheets.json` **4 条**（Running / Regular / Cursive / Clerical） |
| **habit logs** | `json/habit_logs.json` **4 条**（对齐 Entry Velocity sparkline） |
| **copy 目标** | `Documents/practice_sheets_v1.json` · `Documents/habit_logs_v1.json` |
| **form photo** | 2 张 ERROR BUILD → `user_media/photos/demo-running-practice.png` · `demo-clerical-rubbing.png` |
| **prefs** | `welcomeAccepted` · `coin_balance: 25` · `free_remaining_v1: 2` · `last_sheet_draft_v1: demo-sheet-running-1` · `templates_unlocked_v1: [uy_clerical_rubbing_pj]` |
| **bundleId** | `test.duckegg.ios` |

## 与 Runioy / Petloo 差异

| 项 | Inkloo | 典型 prefs 串包 |
|----|--------|----------------|
| vault 存储 | **`UyPrefsStorePj.uyLoadSheetsPj`** 读 `Documents/practice_sheets_v1.json` | `{{FILE:json/xxx.json}}` 写入 prefs key |
| manifest copy | **`copy[].to`** 直接映射 Documents 文件名 | 多为 prefs + 可选 media copy |
| 列表字段 | `UyPracticeSheetPj.uyFromJsonPj`（`scriptStyle` / `characterSlots` / `photoRelativePath`） | 各包 Entity 不同 |

**Agent 必做**：读 `uy_prefs_store_pj.dart` 确认 vault 走 **Documents 文件**还是 **SharedPreferences JSON 串**，勿一律抄 Runioy prefs 模式。

## 标准流程

```bash
cd Inkloo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

## 校验

```bash
# 须在 Flutter 工程根（含 pubspec.yaml），勿在 demo_mock/ 子目录
cd Inkloo && python3 demo_mock/audit_demo_mock.py .
```

| 踩坑 | 现象 | 处理 |
|------|------|------|
| audit 路径错 | `Not a Flutter project: .../demo_mock` exit 2 | 传 **项目根** `.`，非 `demo_mock/` |
| 占位图未生成 | import 报「缺少源文件 …/demo-running-practice.png」 | 先 `python3 generate_media.py` |
| Documents vault 空态 | prefs 正常但 Shelf 空列表 | 查 `Documents/practice_sheets_v1.json` 是否存在，勿只 grep plist |

## 执行记录（2026-07-02 对话 · clear + import）

| 步骤 | 结果 |
|------|------|
| `generate_media.py` | 2 PNG（~17KB ERROR BUILD） |
| `audit_demo_mock.py .` | OK |
| `import_demo.py clear --udid 78E6A252-…` | 删 vault 文件 + `user_media` + 5 prefs keys |
| `import_demo.py import --udid 78E6A252-…` | 4 copy 项 + prefs（`flutter.` 前缀） |

**导入后验收**（Documents 型 vault）：

```bash
UDID=78E6A252-8692-423B-BFCC-FA9237C779CE
BUNDLE=test.duckegg.ios
C=$(xcrun simctl get_app_container $UDID $BUNDLE data)
plutil -p "$C/Library/Preferences/$BUNDLE.plist" | rg 'flutter\.'
ls "$C/Documents/" practice_sheets_v1.json habit_logs_v1.json
ls "$C/Documents/user_media/photos/"
python3 -c "import json; print(len(json.load(open('$C/Documents/practice_sheets_v1.json'))))"
# 期望：flutter.welcomeAccepted / coin_balance / … · 4 sheets · 2 PNG
```

冷启动后预期：跳过 Welcome · Script Entry Velocity 有 sparkline · Shelf 4 条 · Atelier 25 coins · Continue Last Sheet → Running draft。

## 沉淀

- `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md` §Inkloo 标准流程 · §audit 路径 · §Documents vault 验收
- 首条对齐 `ROUTE_DEMO_PLAN.md`：Running Horizontal Sweep + Evening practice + Shelf Hero

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
