# Quiloo · demo_mock 灌数 + 选中态对比度修复（20260709）

> 已归档 · `output/Quiloo-Swift/Quiloo/` · `h5_swift_shell` · 主文件 `h5_site/pyquy_entry.htm` · `bundleId: com.quiloo.pureink`

## 背景

用户要求用 mock 执行 `clear` / `import` 做上架截图灌数；随后反馈 Welcome 印章 checkbox 与 New Sheet 书体 Tag 等**激活态对比度不足**（多处同类）。

## 1. demo_mock 脚手架 + 灌数

### 原状

- 包内无 `demo_mock/` 目录
- 模拟器已 boot：`iPhone 16 Plus 1` · `78E6A252-8692-423B-BFCC-FA9237C779CE`
- App 已安装，WebKit `localstorage.sqlite3` 已生成

### 产出路径

`Quiloo/demo_mock/`

| 文件 | 说明 |
|------|------|
| `manifest.json` | `storageBackend: h5_webLocalStorage` · `bundleId: com.quiloo.pureink` |
| `import_demo.py` | `find_localstorage_db` + UTF-16-LE `ItemTable` 读写 · `Documents/sheets/` 复制 |
| `generate_media.py` | 4 张 ERROR BUILD 占位 PNG |
| `json/drills.json` | 4 条 DrillSession（3 条带 photo） |
| `json/paths.json` | 4 条 PathProgress |
| `json/ink_ledger.json` | 1 条 ink ledger |

### localStorage 键（对齐 `pyquy_entry.htm` persist）

| Key | 灌入值 |
|-----|--------|
| `welcome_accepted_v1` | `"1"` |
| `free_remaining_v1` | `"2"` |
| `coin_balance_v1` | `"480"` |
| `pyquy_store_pick_v1` | `"01Quill"` |
| `pyquy_drills_v1` | 4 条 JSON |
| `pyquy_paths_v1` | 4 条 JSON |
| `pyquy_ink_ledger_v1` | 1 条 JSON |

### 标准命令

```bash
cd Quiloo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
python3 import_demo.py import --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
# Simulator 图标冷启动（勿 Hot Restart）
```

### 验收（20260709）

| 检查项 | 结果 |
|--------|------|
| `generate_media.py` | ✅ 4 PNG |
| `clear` | ✅ 8 localStorage keys + sheets 文件 |
| `import` | ✅ 4 copy + 7 localStorage keys |
| DB 抽查 | drills×4 · paths×4 · coins=480 · welcome=1 |

## 2. 选中态 / checkbox 对比度不足

### 现象

| 位置 | 表现 |
|------|------|
| Ink Pledge 印章 | 点选后仅淡橙描边，橙底白字被抹平 |
| New Sheet 书体 Tag | `is-selected` 时标签文字消失（白字 + 米白底） |
| Drills 筛选 Tag | 同类 |

### 根因

`pyquy_entry.htm` 性能段 `/* === Perf: aggressive === */` 对 `.c-pyquy-Tag`、`.c-pyquy-welcome-seal-deco` 等统一 `background:#FFFBF5!important`，**覆盖**了 `.is-selected` / `.is-stamped` 的交互态背景；Tag 仍保留 `color:#fff` → 白字不可读。

### 修复（`h5_site/pyquy_entry.htm`）

1. **Perf 段后加例外**（含 `!important`）：`.c-pyquy-Tag.is-selected`、`.c-pyquy-welcome-check.is-stamped .c-pyquy-welcome-seal-deco`、`.is-ready` 待选提示
2. **加强基础态**：印章默认边框/文字加深；`is-ready` 橙边 + 浅橙底；`is-stamped` 橙底白字 + 外圈高亮
3. **`prefers-color-scheme: dark`** 同步选中态例外

### 回归点

- Welcome：滚到底 → 点印章 → 橙底可见 → Stamp & Enter 可点
- New Sheet Step 1：选 Kaishu/Xingshu 等 → teal 底白字可读 + 印角标
- Drills 筛选 Tag 同上

## 未改

- Swift 壳 / Bridge 业务逻辑
- canonical `scripts/demo_mock/import_demo.py`（仅包内扩展 h5 后端）
- Git commit（用户未要求）

## 关联坑

- 灌数后须 **Simulator 冷启动**；WebKit localStorage 与 entry URL origin 绑定
- H5 monolith 加 `Perf: aggressive` 扁平化背景时，**须同步为 `.is-selected` / `.is-stamped` 等交互态写例外**（Quiloo 首报；其他 h5_shell 若有同类 perf 块需自查）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]] §Pawioo / h5_shell
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-demo-mock灌数-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
