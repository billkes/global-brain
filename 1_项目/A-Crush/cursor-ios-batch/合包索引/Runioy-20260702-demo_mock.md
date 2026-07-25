# Runioy demo_mock 演示数据包（2026-07-02）

> 包：`Runioy-Flutter` · 前缀 `fapon` · vault key `drill_album_v1`  
> 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md`  
> **commit**：`2fb3177`（`chore(demo): add Runioy drill album mock bundle for screenshots`）

## 原状

- Phase 8 仅脚手架：`manifest.json` 空 `copy`/`placeholders`，无 `json/*.json`
- `import_demo.py` 缺 `terminate_app` + `flush_prefs_daemon` + JSON 紧凑化

## 修复

| 项 | 内容 |
|----|------|
| **vault** | `json/drill_album.json` **4 条**（Calves / Quads / Core / Remix） |
| **form photo** | 2 张 ERROR BUILD 占位 → `user_media/photos/demo_*_form.png` |
| **prefs** | `welcomeAccepted` · `coin_balance: 25` · `free_remaining_v1: 3` · `weekly_goal_target_v1: 5` · `theme_pack_unlocks_v1: [starter]` |
| **脚本** | 同步 canonical `import_demo.py`（terminate + cfprefsd + compact JSON） |

## 标准流程

```bash
cd Runioy/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

## 校验

```bash
python3 audit_demo_mock.py .
```

## 沉淀

- `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md` §Runioy 标准流程
- 首条对齐 `ROUTE_DEMO_PLAN.md`：Calves & Achilles + Speed goal + form photo

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
