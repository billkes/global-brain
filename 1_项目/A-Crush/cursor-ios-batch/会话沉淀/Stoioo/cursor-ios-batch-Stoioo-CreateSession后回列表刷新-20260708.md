# Stoioo — Create Session 后回列表刷新（2026-07-08）

> 活跃包 · S08 New Game Night · `#/sessions/new` → `#/sessions`

## 现象

New Game Night 点击 **Create Session** 成功后跳转到 `#/sessions/{id}` 详情，上一级 Sessions 列表未重绘，用户看不到新建项。

## 根因

`createSession()` → `doCreate()` 末尾：

```javascript
router.navigate('#/sessions/'+sess.id);
```

数据已写入 `store.sessions`（`game_sessions_v1`），但路由未回到 Tab 列表页。

## 修复

`doCreate()` 成功回调改为与 `saveAdaptation` 回 Scripts 列表同模式：

```javascript
router.navigate('#/sessions', true);
```

- `replace: true` → `dispatch()` → `renderSessions()` 重读 `localStorage`
- 无需单独 `refreshView`（同步 store）

## 改动文件

| 文件 | 要点 |
|------|------|
| `assets/rvszp_vault/rvszp_entry.htm` | `createSession` / `doCreate` 导航目标 |

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-NewGameNight表单美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]

## 验收

- [ ] Sessions → New Game Night → Create → 回到 Sessions 列表且含新 title
- [ ] freeRemaining / coin 扣减后再次进入 New Game Night footer 文案正确

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
