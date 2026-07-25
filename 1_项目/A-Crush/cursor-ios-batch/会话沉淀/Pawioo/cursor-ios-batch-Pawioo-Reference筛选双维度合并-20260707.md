# Pawioo Reference 筛选双维度合并（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 产出路径 | `output/Pawioo-Flutter/Pawioo/assets/paaow_vault/paaow_panels/paaow_render.js` |
| 触发 | Reference 页 SPECIES 与 ROOM ZONE 不能同时生效；选 Living 后点 Cat 会丢失 room 参数 |
| 结论 | `renderReference` 已支持 AND 过滤；根因在 `handleChip` 导航时只写单一 query；新增 `navigateReferenceFilter` 合并参数 |

## 1. 现象

- 只选 **Living** 时列表出现 Cat / Dog / Small 三条（按房间筛、物种未参与）。
- 先选 Living 再选 Cat，URL 变为 `#/reference?species=cat`，room 被覆盖。
- 用户期望：Cat + Living → 仅 1 条「Cat · Living Room Calm」。

## 2. 根因

| 层 | 行为 |
|----|------|
| **渲染/过滤** | `renderReference` 对 `params.species` 与 `params.room` 做 AND，逻辑正确 |
| **交互/路由** | `handleChip` 分别 `navigate('#/reference?species=' + val)` 与 `navigate('#/reference?room=' + val)`，每次整段替换 query |

```javascript
// 修复前（互斥）
if (key === 'species') U.router.navigate('#/reference?species=' + val, true);
if (key === 'room') U.router.navigate('#/reference?room=' + val, true);
```

## 3. 修复 ✅

**文件**：`paaow_panels/paaow_render.js`

新增 `navigateReferenceFilter(key, val)`：

1. 从 `U.router.currentParams` 读取现有 `species` / `room`
2. 更新被点击维度；再次点击同一 chip **取消**该维度（与 Journal `filterPet` toggle 一致）
3. 组装 hash：`#/reference?species=cat&room=living`（空维度省略）
4. `U.router.navigate(hash, true)` — replace，不堆栈

```javascript
function navigateReferenceFilter(key, val) {
  var params = U.router.currentParams || {};
  var species = params.species || '';
  var room = params.room || '';
  if (key === 'species') species = species === val ? '' : val;
  else if (key === 'room') room = room === val ? '' : val;
  var hash = '#/reference';
  var parts = [];
  if (species) parts.push('species=' + encodeURIComponent(species));
  if (room) parts.push('room=' + encodeURIComponent(room));
  if (parts.length) hash += '?' + parts.join('&');
  U.router.navigate(hash, true);
}
```

`handleChip` 内 Reference 分支合并为：

```javascript
if ((key === 'species' || key === 'room') && location.hash.indexOf('reference') >= 0) {
  navigateReferenceFilter(key, val);
  return;
}
```

## 4. 验证

- 选 Living → `#/reference?room=living`，3 guides
- 再选 Cat → `#/reference?species=cat&room=living`，1 guide，两行 chip 同时高亮
- 再点 Cat → species 清除，仅 room=living
- 两维均空 → `#/reference`，展示全部 refs

## 5. 可复用模式（已提纯）

→ [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §Tab 内多维筛选 query 合并

| 场景 | 做法 |
|------|------|
| Tab 页多维度 chip 筛选 | 过滤逻辑 AND；navigate 时 **merge** `currentParams`，勿单键覆盖 |
| toggle 取消 | 同值再点清空该维；空 query 时 hash 无 `?` |
| replace | Tab 内 chip 仍用 `navigate(..., true)` |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
