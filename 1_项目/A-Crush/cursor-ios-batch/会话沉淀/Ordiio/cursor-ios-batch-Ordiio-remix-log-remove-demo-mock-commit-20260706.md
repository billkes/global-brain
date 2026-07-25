# Ordiio · Remix 移除 Log · demo_mock 灌数 · 拆分提交

> 日期：2026-07-06  
> 包：`output/Ordiio-Flutter/`  
> 改动：`maora_remix_layer.dart` · `demo_mock/` · 5× git commit

## 背景

用户反馈 Remix 模板页（如 Desk Grid Zones）底部 **Log Before-After** 不合理，应移除；随后 `/hukess-start` 要求用 mock 清理并导入演示数据；最后 `/hukess-commit` 拆分本地全部变更为 5 次中文提交。

## 1. Remix 页移除 Log Before-After

**决策**：Remix 专注配置与保存；Before-After 保留在 Tip Detail、ZoneAtlas Quick Actions、Tab FAB 等入口。

**改动**：`maora_remix_layer.dart` 删除 Log 按钮及 `maora_before_after_layer` 引用；保留 `_maoraBeforeNote` / `_maoraAfterNote` 的 load/save 以兼容已存 tip。

## 2. demo_mock 补全与灌数

### 原状

Phase 8 脚手架仅有空模板 `manifest.json`，无 `json/*.json`、无占位图。

### 补全

| 项 | 内容 |
|----|------|
| **vault** | `json/tips_store.json` **4 条**（Kitchen / Closet / Office / Bathroom） |
| **prefs key** | `tips_store_v1: "{{FILE:json/tips_store.json}}"` |
| **其他 prefs** | `welcomeAccepted: true` · `atlas_guide_dismissed_v1: true` · `coin_balance: 25` · `free_remaining_v1: 2` · `zone_pins_v1: [kitchen, office]` |
| **占位图** | 4 张 ERROR BUILD PNG → `user_media/photos/mock_ordiio_*.png` |
| **脚本** | 从批次 canonical `scripts/demo_mock/` 复制三件套 |

### 模拟器验收（iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE`）

| 检查项 | 结果 |
|--------|------|
| `audit_demo_mock.py` | ✅ OK |
| `flutter.tips_store_v1` | 4 条紧凑 JSON |
| Documents 占位图 | 4 张 |

### 标准命令

```bash
cd Ordiio/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

## 3. 拆分提交（5 commit）

| SHA | 类型 | 说明 |
|-----|------|------|
| `8afc182` | chore(assets) | 压缩面板位图 + image_prompts + 资源布局 + `render_ordiio_export_frame.py` |
| `403e0b7` | feat(Ordiio) | IAP catalog / Coin Store / 购买服务 / iOS StoreKit·Pods |
| `995a3af` | feat(Ordiio) | 主流程 UI（含 Remix 相册选图、移除 Log、Atlas 引导等） |
| `5ddc3a9` | feat(demo_mock) | 4 条 tips + 占位图 + canonical import |
| `6b52f10` | docs(Ordiio) | 功能文档 + 本包维度锁 |

本地领先 `origin/master` 5 commit，未 push。

## 与前序会话关系

- Quick Actions / Log 写回逻辑见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Ordiio/cursor-ios-batch-Ordiio-quickactions-log-checklist-ui-20260706]]（Remix Log 曾修复 draft 回写，本轮从产品层移除入口）
- demo_mock 流程对齐 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Nailoo/cursor-ios-batch-Nailoo-demo-mock-bloom-ui-20260706]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
