# Wardio demo_mock 演示数据包（2026-07-03）

> 包：`Wardio-Flutter` · vault **`looks_store_v1` prefs JSON 串**  
> **状态**：bundle 完整 · **已 clear + import**（iPhone 16 Plus 1）

## 原状

- `demo_mock/` 为 Phase 8 空模板（无 `json/*.json`、无 placeholders）
- `/hukess-start` 要求 clear + import 前先补全 bundle

## 数据

| 项 | 内容 |
|----|------|
| **looks** | `json/looks.json` **4 条**（Spring Work / Summer Brunch / Autumn Casual / Winter Formal） |
| **首条** | harmony 88 · Spring + Work + Pastel · ref + mirror 图 |
| **占位图** | 5 张 ERROR BUILD |
| **prefs** | `welcomeAccepted` · `coin_balance: 25` · `free_remaining_v1: 2` · `looks_store_v1` |
| **bundleId** | `test.duckegg.ios` |

## 标准流程

```bash
cd Wardio/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动
```

## 执行记录（2026-07-03）

| 步骤 | 结果 |
|------|------|
| 补全 manifest + looks.json | OK |
| `generate_media.py` | 5 PNG |
| `audit_demo_mock.py ..` | OK |
| `clear --udid 78E6A252-…` | cleared 6 prefs keys |
| `import --udid 78E6A252-…` | 5 copy + 4 prefs keys |

**UDID**：`78E6A252-8692-423B-BFCC-FA9237C779CE`（iPhone 16 Plus 1）

冷启动预期：跳过 Welcome · BlendDesk 4 looks · 88.0 Avg Harmony · Free exports remaining: 2 · Coin Store 25 coins。

## 关联

- `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md`
- Entity：`WrduiLookuiRecord.wrduiFromJsonui` · store key `looks_store_v1`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
