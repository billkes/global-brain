# Bakioo demo_mock 演示数据包（2026-07-03）

> 包：`Bakioo-Flutter` · vault **`bakioo_recipes_v1`**（SharedPreferences JSON 串）  
> **状态**：bundle 完整 · **已 clear + import**（iPhone 16 Plus 1）

## 数据

| 项 | 内容 |
|----|------|
| **recipes** | `json/recipes.json` **4 条**（3 active + 1 archived） |
| **首条** | Sunday Sourdough · prep + daily line + session 附图 |
| **占位图** | 5 张 ERROR BUILD → 4 card + 1 session finish |
| **prefs** | `welcomeAccepted` · `coin_balance: 25` · `free_remaining_v1: 2` · `batch_tag_free_v1: 2` · `bakioo_recipes_v1` |
| **bundleId** | `test.duckegg.ios` |

## 标准流程

```bash
cd Bakioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动
```

## 执行记录（2026-07-03）

| 步骤 | 结果 |
|------|------|
| `generate_media.py` | 5 PNG |
| `audit_demo_mock.py ..` | OK |
| `clear --udid 78E6A252-…` | cleared 6 prefs keys |
| `import --udid 78E6A252-…` | 5 copy + 5 prefs keys |

冷启动预期：跳过 Welcome · Heatshelf 3 条 · Crumbvault Active 3 + Archived 1 · Batchroom 25 coins / free exports 2。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
