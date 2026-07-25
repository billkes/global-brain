# Pawioo · demo_mock 补全 + 模拟器清理灌数

> 日期：2026-07-07  
> 产出：`output/Pawioo-Flutter/Pawioo/demo_mock/`  
> 批次：`task.csv` → Pawioo（活跃 · h5_shell）

## 背景

用户 `/hukess-start` 要求用 mock 清理并导入演示数据，用于上架截图。

## 关键差异（h5_shell）

| | tool_flutter | Pawioo h5_shell |
|--|--------------|-----------------|
| vault 存储 | `shared_preferences`（`flutter.*` 前缀） | WebKit **localStorage**（`ItemTable` · UTF-16-LE） |
| 欢迎页 | `welcomeAccepted` | `welcome_accepted_v1`（bool 字符串 `"true"`） |
| 余额 | `coin_balance` | `coin_balance_v1`（int 字符串） |
| 附件路径 | `user_media/photos/` | `selfies/mock_pawioo_*.png`（Bridge `_persistaoImage`） |
| import 目标 | `Library/Preferences/<bundleId>.plist` | `Library/WebKit/.../LocalStorage/localstorage.sqlite3` |

**须先冷启动一次 Pawioo**，WebKit localStorage DB 才会生成；否则 import 报错。

## demo_mock 补全

### 原状

无 `demo_mock/` 目录；Phase 8 脚手架未写入（h5_shell 未跑 Phase 8 demo_mock）。

### 修复

| 项 | 内容 |
|----|------|
| **manifest** | `storageBackend: h5_webLocalStorage` · `webLocalStorage` 7 keys |
| **宠物** | `json/pets.json` **2 条**（Mochi 猫 · Kuro 狗） |
| **日志** | `json/logs.json` **4 条**（hiding / appetite / pacing / grooming） |
| **占位图** | 4 张 ERROR BUILD PNG → `Documents/selfies/` |
| **localStorage 值** | `welcome_accepted_v1: true` · `coin_balance_v1: 25` · `free_remaining_v1: 2` |
| **脚本** | `import_demo.py` 扩展：`find_localstorage_db` + `apply_web_local_storage`（UTF-16-LE） |

### 模拟器验收（iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE`）

| 检查项 | 结果 |
|--------|------|
| `generate_media.py` | ✅ 4 PNG |
| `clear` | ✅ selfies/voice/exports + 8 localStorage keys |
| `import` | ✅ 4 copy + 7 localStorage keys |
| `paaow_pets_v1` | 2 条（Mochi · Kuro） |
| `paaow_logs_v1` | 4 条 |
| `free_remaining_v1` | 2 |
| `coin_balance_v1` | 25 |

### 标准命令

```bash
cd Pawioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 Hot Restart / 勿 flutter run）
```

## 排查 localStorage

```bash
DB=$(find "$(xcrun simctl get_app_container <UDID> test.duckegg.ios data)/Library/WebKit" -name localstorage.sqlite3 | head -1)
python3 -c "
import sqlite3, json
c=sqlite3.connect('$DB')
for k in ['welcome_accepted_v1','paaow_pets_v1','paaow_logs_v1','coin_balance_v1']:
 r=c.execute('SELECT value FROM ItemTable WHERE key=?',(k,)).fetchone()
 print(k, r[0].decode('utf-16-le')[:80] if r else 'MISSING')
"
```

## 未改

- H5 vault JS 业务逻辑
- canonical `scripts/demo_mock/import_demo.py`（仅 Pawioo 包内扩展）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]] §Pawioo
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
