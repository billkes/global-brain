# Hathoo · demo_mock 脚手架 + 模拟器 clear/import 灌数

> 日期：2026-07-09  
> 产出：`output/Hathoo-OC/Hathoo/demo_mock/` · `Hathoo/HathooIAP.storekit`  
> 批次：`task.csv` → Hathoo（已归档 · h5_oc_shell）

## 背景

用户要求「用 mock 帮我清理和导入」，用于上架截图 / 模拟器验收演示数据。

## 关键差异（h5_oc_shell）

| | tool_flutter | Hathoo h5_oc_shell |
|--|--------------|-------------------|
| vault 存储 | `shared_preferences`（`flutter.*` 前缀） | WebKit **localStorage**（`ItemTable` · UTF-16-LE） |
| 欢迎页 | `welcomeAccepted` | `welcome_accepted_v1`（JSON bool） |
| 余额 | `coin_balance` | `coin_balance_v1`（JSON number） |
| 附件路径 | `user_media/photos/` | `photos/` · `sketches/`（Bridge `writeFile` / `pickImage`） |
| import 目标 | `Library/Preferences/<bundleId>.plist` | `Library/WebKit/.../LocalStorage/localstorage.sqlite3` |

H5 `U.store` 经 `JSON.parse(localStorage.getItem(key))` 读取，灌数值须与 `JSON.stringify` 同形。

## demo_mock 补全

| 项 | 内容 |
|----|------|
| **manifest** | `storageBackend: h5_webLocalStorage` · `bundleId: test.duckegg.ios` |
| **schools** | 3 条（Hatha Lv2 · Vinyasa Lv2 · Yin Lv1，含累计分钟） |
| **practice** | 4 条（Paths/Practice/Export 截图可用） |
| **duration** | 4 条 Lookup 行 |
| **sketches** | 2 条（Warrior II · Down Dog + 占位图） |
| **占位图** | 4 张 ERROR BUILD PNG → `Documents/photos/` · `Documents/sketches/` |
| **经济态** | `coin_balance_v1: 25` · `free_remaining_v1: 2` · `accent_unlocked_v1: true` |
| **StoreKit** | `HathooIAP.storekit` 补全 `Hatha00`–`Hatha18` + 保留 Plaza `311400` |
| **脚本** | `import_demo.py` 扩展：`find_localstorage_db` + `apply_web_local_storage`（UTF-16-LE） |

## 模拟器验收（iPhone 16 Plus 2 · `97EE4809-08CD-4E57-BFAE-5C722DF853B5`）

| 检查项 | 结果 |
|--------|------|
| `generate_media.py` | ✅ 4 PNG |
| `clear` | ✅ 14 localStorage keys |
| `import` | ✅ 4 copy + 13 localStorage keys |
| `welcome_accepted_v1` | true |
| `hahv_practice_v1` | 4 条 |
| `coin_balance_v1` | 25 |

## 标准命令

```bash
cd Hathoo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 Hot Restart）
```

## 未改

- H5 vault JS 业务逻辑（`hahv_entry.htm`）
- canonical `scripts/demo_mock/import_demo.py`（仅 Hathoo 包内扩展 h5 后端）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]] §Pawioo / h5_shell
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
