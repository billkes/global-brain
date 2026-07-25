# Skinoo demo_mock 演示数据包（2026-07-03）

> 包：`Skinoo-Flutter` · vault **SharedPreferences JSON 串**（`skinoo_*_v1`）  
> **状态**：bundle 完整 · **已 clear + import**（iPhone 16 Plus 1）

## 原状

- `demo_mock/` 为 Phase 8 脚手架模板（无 `json/*.json`、无 placeholders）
- manifest 误用 `coin_balance`（App 实际 key 为 **`coin_balance_v1`**）

## 数据

| 项 | 内容 |
|----|------|
| **folders** | `json/folders.json` **4 条**（Spring×2 / Summer×1 / Autumn×1） |
| **plans** | `json/plans.json` 4 条（每 folder 一条 AM/PM） |
| **combos** | `json/combos.json` **4 条**（含 `labelPhotoPath`） |
| **follow_pins** | `json/follow_pins.json` 3 条 |
| **goals** | `json/goals.json` 4 条（四季 target/completed） |
| **checkins** | `json/checkins.json` 3 条 |
| **占位图** | 4 张 ERROR BUILD → spring serum / summer spf / autumn cream / spring mask |
| **prefs** | `welcomeAccepted` · `coin_balance_v1: 25` · `free_remaining_v1: 2` · 6 vault keys |
| **bundleId** | `test.duckegg.ios` |

## 标准流程

```bash
cd Skinoo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动
```

## 执行记录（2026-07-03）

| 步骤 | 结果 |
|------|------|
| 补全 manifest + 6 json | OK |
| `generate_media.py` | 4 PNG |
| `audit_demo_mock.py .` | OK |
| `clear --udid 78E6A252-…` | cleared 9 prefs keys |
| `import --udid 78E6A252-…` | 4 copy + 9 prefs keys |

冷启动预期：跳过 Welcome · Glowplan Spring 2 folder + 3/7 进度圆环 · FollowShelf 7 条（3 pin + 4 combo）· Dermal 25 coins / free 2。

## 沉淀

- 参考：`2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md`
- Entity：`IkbsyRoutineIksFolderby` / `IkbsyComboIksJournalby` 等 `iksFromJsonMe`
- Repo keys：`ikbsy_repo_iks_gate_kp.dart`

## hukess-end（2026-07-03）

| 项 | 结果 |
|----|------|
| 触发 | `/hukess-start` clear import → `/hukess-end` |
| 模拟器 | iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE` |
| 索引 | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-hukess-session-20260703.md` §Skinoo demo_mock |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
