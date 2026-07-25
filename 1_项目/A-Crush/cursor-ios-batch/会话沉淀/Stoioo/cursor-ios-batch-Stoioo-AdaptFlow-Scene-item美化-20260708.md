# Stoioo · Adapt Flow Scene item 美化（20260708）

> 路由 `#/scripts/:id/adapt` · 接续 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-AdaptFlow上下文与Scene可读性-20260708]]

## 现象

Scene beats 折叠行可读性已改善，但展开态仍偏素：label/输入层级弱、Role slot 内 `tagHtml` 与 Clue gate 标签错位、整卡可点导致误触输入、留白过多。

## 修复（Stoioo 视觉锁 · 短文案 · 勿照抄 Naiioo）

| 区域 | 改动 |
|------|------|
| 卡片 | 左 3px rail；折叠态 outline rail / 展开 primary rail + 轻 shadow |
| 头部 | 序号 badge `01`…；时长 pill；圆形 chevron（折叠 ↓ / 展开 ↑）；展开浅绿底 |
| 表单 | `c-rvszp-adapt-field` 三组：Duration（stepper 居中 bordered control）/ Role slot / Clue gate |
| 文案 | 展开副标题 `Duration, role, and clue gate`；placeholder 一句 |
| 交互 | `data-action="expand-node"` **仅挂 head**；body `stopPropagation`；去掉 body 内 tag |
| 同步 | 折叠态改 role → 更新 `__sub` 为 `Player X · tap to edit` |

## 产出

| 文件 | 要点 |
|------|------|
| `Stoioo/assets/rvszp_vault/rvszp_entry.htm` | CSS `c-rvszp-expansion__beat` / `c-rvszp-adapt-field*` · `renderAdapt()` · role change handler |
| `data/static/component_kit/data_display/expansion_tile.md` | 变体 `adapt_flow_body` |
| `data/static/component_kit/feedback/skeleton.md` | 组件级 Builder / CSS modifier 总表续补（用户验收满意） |

## 验收

- [ ] Scene 展开：三组 field 层级清晰，无 tag 错位
- [ ] 点输入框不折叠/展开
- [ ] chevron 方向符合折叠/展开态
- [ ] 改 role 后折叠副标题同步

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-AdaptFlow上下文与Scene可读性-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
