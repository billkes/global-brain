# Stoioo · demo_mock 脚手架 + 模拟器 clear/import 灌数

> 日期：2026-07-08  
> 产出：`output/Stoioo-H5/Stoioo/demo_mock/`  
> 批次：`task.csv` → Stoioo（活跃 · h5_shell）

## 背景

用户 `/hukess-start` 要求用 mock 执行 `clear` 与 `import`，用于上架截图 / 真机验收演示数据。

## 原状

- 无 `demo_mock/` 目录
- 模拟器已 boot：`iPhone 16 Plus 1` · `78E6A252-8692-423B-BFCC-FA9237C779CE`
- App 已安装（`test.duckegg.ios`），WebKit `localstorage.sqlite3` 可用

## h5_shell 存储（与 Naiioo 同源）

| | 说明 |
|--|------|
| 后端 | WebKit **localStorage**（`ItemTable` · UTF-16-LE） |
| 欢迎 | `welcome_accepted_v1` → JSON bool |
| 经济 | `coin_balance_v1` · `free_remaining_v1` · `split_view_unlocked_v1` |
| Vault | `adapted_scripts_v1` · `game_sessions_v1` · `archive_index_v1` · `scene_passcodes_v1` · `timing_marks_v1` |
| 附件 | `photos/mock_*.png` → Bridge `pickImage` / `referencePath` |
| 脚本 | 复用 Naiioo 包内 `import_demo.py`（含 `h5_webLocalStorage` 分支） |

## demo_mock 补全

| 项 | 内容 |
|----|------|
| **manifest** | `storageBackend: h5_webLocalStorage` · `bundleId: test.duckegg.ios` |
| **adapted** | 3 条（petal-poison / midnight-ikebana / thorn-witness + template + nodes） |
| **sessions** | 4 条（active 3 + completed 1 · checklist 进度混态） |
| **archive** | 3 条（Case File 详情可用） |
| **passcodes** | 3 条（8 位码 · ledger 可验） |
| **timing_marks** | 4 条（start/end + voice memo 路径占位） |
| **占位图** | 5 张 ERROR BUILD PNG → `Documents/photos/` |
| **经济态** | `coin_balance_v1: 120` · `free_remaining_v1: 1` · split 已解锁 |

## 标准命令

```bash
cd Stoioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
python3 import_demo.py import --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
# Simulator 图标冷启动
```

## 模拟器验收（2026-07-08）

| 检查项 | 结果 |
|--------|------|
| `generate_media.py` | ✅ 5 PNG |
| `clear` | ✅ photos/voice/exports + 12 localStorage keys |
| `import` | ✅ 5 copy + 10 localStorage keys |
| `game_sessions_v1` | 4 条 |
| `adapted_scripts_v1` | 3 条 |
| `archive_index_v1` | 3 条 |
| `coin_balance_v1` | 120 |

## 未改

- H5 vault 业务逻辑（`rvszp_entry.htm`）
- canonical `scripts/import_demo.py`（Stoioo 包内 copy 自 Naiioo 扩展版）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-demo-mock灌数-20260708]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]] §Stoioo
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
