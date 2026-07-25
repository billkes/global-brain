# Naiioo — Skeleton 骨架屏与搜索框修复（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · component kit `feedback/skeleton` · S04 Inspiration / S07 Ledger

## 背景

Simulator 验收：Inspiration / Ledger 顶部各出现 **3 条灰色 shimmer 条**（skeleton row），与下方已加载内容（chips、卡片、空状态）**同时常驻**；Inspiration 搜索框 **每输入一字即失焦**，需重复点击才能继续输入。

## 问题诊断

| 项 | 说明 |
|----|------|
| **现象 A** | 重启 App 后 Tab1/Tab2 顶部 3 条 skeleton 不消失；输入搜索后 skeleton 消失（副作用） |
| **现象 B** | 搜索框一次只能输入一个字符 |
| **组件** | `c-zsnar-skeleton c-zsnar-skeleton--row` × 3（kit `feedback/skeleton` row 变体，72px） |
| **根因 A** | 旧 `skeletonOnce(key)` 在**同一次** `render()` 内既写 `sessionStorage` 又输出 skeleton，且与真实列表/chips **拼接在同一 HTML**；无自动二次 `dispatch()`，骨架永不替换 |
| **根因 B** | `input` 事件每 keystroke 调用 `router.dispatch()` → `root.innerHTML = render(...)` 销毁输入 DOM → 焦点丢失 |
| **设计意图** | 功能文档：「skeleton rows on first paint」；kit：「数据就绪后替换」—— 数据实际来自 `localStorage` 同步读取，无异步等待 |

## 修复

**文件**：`Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js`

### 1. Skeleton 两阶段渲染

- 删除 `skeletonOnce()`，改为 `shouldRevealSkeleton(key)` + `markSkeletonShown(key)`
- 首次进入 Inspiration / Ledger：**仅**输出 3 条 skeleton（不输出 chips / 列表 / 空状态）
- `afterMount` 检测 `.c-zsnar-skeleton` 存在时，`scheduleSkeletonReveal(path)` 在 **850ms** 后 `router.dispatch()` 渲染完整内容
- 同会话内 `sessionStorage zsnar_sk_*` 仍控制「只闪一次」

### 2. 搜索框 debounce + 焦点恢复

- `input` → 200ms debounce 再 `dispatch()`（非每字即时）
- `inspirationSearchFocusPending` + `afterMount` 内 `focus()` / `setSelectionRange` 恢复光标
- 过滤时对 query `trim()`，输入过程保留原始值

## 关键代码位置

| 符号 | 行域（约） |
|------|-----------|
| `SKELETON_MS = 850` | ~637 |
| `renderInspiration` early return | ~787 |
| `renderLedger` early return | ~928 |
| `scheduleSkeletonReveal` in `afterMount` | ~1896 |
| 搜索 debounce / focus restore | ~1900–1920 |

## 验证

1. 冷启动 → Inspiration：先见 3 条 skeleton，~0.85s 后变为 chips + 内容，**无叠层**
2. 切 Ledger：同上，空状态不与 skeleton 并存
3. Inspiration 搜索：可连续输入多字，列表 debounce 过滤，焦点不丢
4. 同会话再次进入两 Tab：不再出现 skeleton

## 跨包提示

同类 `h5_shell` monolith 若 `skeletonOnce` + 同帧拼内容 + `input→dispatch`，复现相同 bug；见 [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §8。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
