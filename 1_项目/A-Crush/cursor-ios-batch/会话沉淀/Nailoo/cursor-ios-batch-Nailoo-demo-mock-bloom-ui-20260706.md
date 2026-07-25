# Nailoo · demo_mock 补全 + Bloom 导出按钮移除

> 日期：2026-07-06  
> 产出：`output/Nailoo-Flutter/Nailoo/`  
> 批次：`task.csv` → Nailoo（活跃）

## 背景

用户 `/hukess-start` 要求补全 demo_mock 并在模拟器执行清理 + 导入；后续截图反馈 Bloom 页右上角 Export 按钮需移除。

## demo_mock 补全

### 原状

Phase 8 脚手架：`manifest.json` 空 `copy`/`placeholders`，无 `json/*.json`；`audit_demo_mock.py` 不通过。

### 修复

| 项 | 内容 |
|----|------|
| **vault** | `json/folio_entries.json` **4 条**（French / Glitter / Minimal / Floral） |
| **prefs key** | `folio_entries_v1: "{{FILE:json/folio_entries.json}}"` |
| **占位图** | 4 张 ERROR BUILD PNG → `user_media/photos/mock_nailoo_*.png` |
| **prefs 值** | `welcomeAccepted: true` · `coin_balance: 25` · `free_remaining_v1: 3` |
| **首条对齐 ROUTE** | *Soft pink French tips* · OPI Bubble Bath · Spring · Nude |

### 模拟器验收（iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE`）

| 检查项 | 结果 |
|--------|------|
| `audit_demo_mock.py` | ✅ OK |
| `flutter.folio_entries_v1` | 4 条 JSON 串 |
| `flutter.free_remaining_v1` | 3（导出演示从 3 次起） |
| Documents 占位图 | 4 张 |

### 标准命令

```bash
cd Nailoo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

## Bloom UI 调整

移除 `nauji_bloom_uj_tab.dart` 右上角 **Export Backup**（`FontAwesomeIcons.fileExport`）按钮及 `_naujiShowujBackupSheet` 备份导出逻辑；删除 `nauji_export_uj_gate.dart` / `nauji_dialog_uj_gate.dart` 引用。

筛选激活时仍保留「清除筛选」（`filterCircleXmark`）；无筛选时 AppBar actions 为 `null`。

## 未改

- 条目详情页 Quick Share Card / Export Prep Card 导出流程
- Profile Coin Store

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
