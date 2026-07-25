# Naiioo · 内购弹层关闭与视觉重构

> 日期：2026-07-08  
> 包：`Naiioo-H5` · `h5_shell`  
> 工作区：`output/Naiioo-H5/Naiioo/`

## 背景

用户在 Simulator 验收 Coin Store 时反馈：

- 打开内购后无法关闭或返回
- 修复后弹窗内出现两个关闭按钮，且都无法点击关闭
- 内购页视觉偏弱，像默认白卡网格，不符合 Naiioo 的美甲 / Art Deco 主题

## 根因

| 项 | 说明 |
|----|------|
| 关闭事件失效 | Store 通过 `showPortal()` 挂到 `document.body`，原全局点击委托只绑定在 `#zsnar-shell-root`，收不到 portal 内点击 |
| 二次失效 | 给 Store sheet 加了 `onclick="event.stopPropagation()"`，导致 portal 级点击委托仍收不到右上角 X / 底部 Close |
| 双关闭按钮 | 首次修复保留了底部 `Close`，同时新增右上角 X |
| 返回栈 | Store 是临时 DOM portal，不是 hash overlay；打开时不进 history，系统返回不会自动关闭 |
| 视觉弱 | `renderStoreModal()` 使用简单 `<div>` + inline 样式，商品 tile 没有主题层次 / 推荐标识 / 票券区分 |

## 修复

### 交互

| 文件 | 变更 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | 新增 `openStoreModal()`、`bindPortalStoreActions()`，portal 内自行处理 `store-close` / `purchase` |
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `openStoreModal()` 打开时 `history.pushState({ zsnarPortal: 'store' })`，`popstate` 时关闭 portal |
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `closePortal(fromPopState)` 关闭 DOM，并在非 popstate 关闭时回退 history |
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | 删除 sheet inline `stopPropagation`；遮罩关闭只在 `ev.target === scrim` 时触发 |
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | 删除底部 `Close`，只保留右上角 X |

### 视觉

| 区块 | 变更 |
|------|------|
| Sheet | 增加 `Naiioo Coin Atelier` kicker、标题 `Choose Your Lacquer Pack`、右上角圆形关闭按钮 |
| Balance Hero | 绿金渐变、coin icon 徽章、余额分层展示 |
| Everyday packs | 商品从默认白卡改为主题卡片，热门档位加 `Popular` 徽标 |
| Limited promo | 改为横向 dashed ticket，带 `Limited` 标、原价删除线与票券缺口 |

## 验证

- `ReadLints`：`zsnar_core.js` / `zsnar_baseline.css` 无诊断错误
- `node --check assets/zsnar_vault/zsnar_panels/zsnar_core.js`：通过
- 静态检查确认无残留 `onclick="event.stopPropagation()"` 和底部 `data-action="store-close">Close`

## 后续注意

- H5 portal 若挂在 `document.body`，不能依赖 `#root` 委托；要么把事件绑到 portal，要么使用 hash overlay stack。
- Sheet 内不要用 inline `stopPropagation()` 阻断事件委托；遮罩误关应在 handler 中用 `target === scrim` 判定。
- 内购页不要只用默认二列白卡，应按主题做 hero / pack / promo 的视觉分层。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 相关：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
