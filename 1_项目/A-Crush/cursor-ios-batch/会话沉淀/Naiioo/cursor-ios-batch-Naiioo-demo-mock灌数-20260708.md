# Naiioo · demo_mock 补全 + 模拟器 clear/import 灌数

> 日期：2026-07-08  
> 产出：`output/Naiioo-H5/Naiioo/demo_mock/`  
> 批次：`task.csv` → Naiioo（活跃 · h5_shell）

## 背景

用户 `/hukess-start` 要求用 mock 执行 `clear` 与 `import`，用于上架截图演示数据。

## 原状

- 无 `demo_mock/` 目录（Phase 8 脚手架未写入）
- 模拟器已 boot：`iPhone 16 Plus 1` · `78E6A252-8692-423B-BFCC-FA9237C779CE`
- App 已安装且 WebKit `localstorage.sqlite3` 已生成

## 关键差异（h5_shell）

| | tool_flutter | Naiioo h5_shell |
|--|--------------|-----------------|
| vault 存储 | `shared_preferences`（`flutter.*` 前缀） | WebKit **localStorage**（`ItemTable` · UTF-16-LE） |
| 欢迎页 | `welcomeAccepted` | `welcome_accepted_v1`（JSON bool `"true"`） |
| 余额 | `coin_balance` | `coin_balance_v1`（JSON number `"25"`） |
| 附件路径 | `user_media/photos/` | `photos/mock_*.png`（Bridge `pickImage` → `Documents/photos/`） |
| import 目标 | `Library/Preferences/<bundleId>.plist` | `Library/WebKit/.../LocalStorage/localstorage.sqlite3` |

H5 `zsnar_core.js` 所有键经 `JSON.parse(localStorage.getItem(key))` 读取，灌数须与 `JSON.stringify` 同形。

## demo_mock 补全

| 项 | 内容 |
|----|------|
| **manifest** | `storageBackend: h5_webLocalStorage` · `bundleId: test.duckegg.ios` |
| **references** | `json/references.json` **4 条**（Chrome / French / Floral / Minimal） |
| **sessions** | `json/sessions.json` **4 条**（completed / upcoming / favorite 混态，供 Ledger / Compare / Insights） |
| **pins** | `json/style_pins.json` **2 条**（mock-ref-01/02） |
| **占位图** | 6 张 ERROR BUILD PNG → `Documents/photos/` |
| **localStorage** | `welcome_accepted_v1: true` · `coin_balance_v1: 25` · `free_remaining_v1: 2` · 三 vault + `zsnar_filter_v1` |
| **脚本** | `import_demo.py` 扩展：`find_localstorage_db` + `apply_web_local_storage` / `clear_web_local_storage`（UTF-16-LE） |

## 模拟器验收

| 检查项 | 结果 |
|--------|------|
| `generate_media.py` | ✅ 6 PNG |
| `clear` | ✅ `photos/` + `voice/` + 7 localStorage keys |
| `import` | ✅ 6 copy + 7 localStorage keys |
| `ledger_sessions_v1` | 4 条 |
| `saved_references_v1` | 4 条 |
| `style_pins_v1` | 2 条 |
| `coin_balance_v1` | 25 |
| `free_remaining_v1` | 2 |

## 标准命令

```bash
cd Naiioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
python3 import_demo.py import --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
# Simulator 图标冷启动（勿 Hot Restart / 勿 flutter run）
```

## 排查 localStorage

```bash
DB=$(find "$(xcrun simctl get_app_container <UDID> test.duckegg.ios data)/Library/WebKit" -name localstorage.sqlite3 | head -1)
python3 -c "
import sqlite3
c=sqlite3.connect('$DB')
for k in ['welcome_accepted_v1','ledger_sessions_v1','saved_references_v1','coin_balance_v1']:
 r=c.execute('SELECT value FROM ItemTable WHERE key=?',(k,)).fetchone()
 print(k, r[0].decode('utf-16-le')[:80] if r else 'MISSING')
"
```

## 未改

- H5 vault JS 业务逻辑（`zsnar_core.js` / `zsnar_render.js`）
- canonical `scripts/demo_mock/import_demo.py`（仅 Naiioo 包内扩展 h5 后端）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]] §Pawioo / h5_shell
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-demo-mock灌数-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
