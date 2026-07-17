# Peopio · Tab1 关系星域落地

日期：2026-07-17

## 结论

Tab1（`#/hub`）从「排练仪表盘」改为「关系星域」首页：打字机问候 + 三轨轨道图 + 见面倒计时 + 记忆褪色卡 + 加人主 CTA；排练向导降级为可展开 vault，预览 marker 全保留。

## 改动

| 文件 | 内容 |
|------|------|
| `HubView.vue` / `HubView.logic.ts` | Circle 五层首屏 + glance 浮层 + vault |
| `page-kit.css` | orbit / countdown / fade / typewriter 样式与动画 |
| `TabBar.vue` | Prepare → Circle |
| `PeopleView.logic.ts` | `#/people?edit=<id>` 直达编辑 |
| 产品文档 | Glance & Note / 功能文档 同步 |

## 数据

全部复用既有 `PersonProfile`（`lastTalkDate` / `upcomingAt` / `avatarPath` / `relationshipTag`），无 store schema 变更。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
