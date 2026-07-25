# 事故报告 · Rolioo WKWebView 真机「点不动 / 发烫 / 进不去」

> **等级**：P1（核心交互不可用，真机必现）  
> **首案**：Rolioo `Bright & Roll` · `h5_swift_shell` · batch TEST-0714  
> **日期**：2026-07-14  
> **状态**：已修复并反哺流水线 + checklist 编组 K

---

## 一、摘要

产包后在 **真机** 验收时，用户反馈 H5 壳「像死机」：Compare Tab 进不去、机身发烫；进入 Board setup 返回后 Hub **完全点不动**。模拟器可复现但较轻，易误判为「网络问题」或「偶发 bug」。

**本质**：不是单点 bug，而是 **WKWebView 下「装饰动画 GPU 底噪 + Vue 路由大 DOM 反复挂载 + 错误 z-index」** 叠加；CDN 加载慢会放大「进不去」体感，但 Tab/子页卡顿的主因在本仓 H5 架构。

---

## 二、时间线与现象

| 阶段 | 用户操作 | 现象 | 设备差异 |
|------|----------|------|----------|
| T0 | 冷启动 CDN prod | 偶发 Load timeout / offline 误报 | 真机蜂窝 >> 模拟器 |
| T1 | Hub → Compare（Tab2） | 2s+ 无响应，像没点上；机身发热 | 真机严重，模拟器轻 |
| T2 | Hub → Board setup → 返回 | 返回后 **全部按钮失效**，持续数秒 | 真机必现 |
| T3 | Live 挑战 → Snap photo | Take Photo 菜单在 challenge 卡片 **下层** | 截图确认 |
| T4 | 录音回放 | iOS 系统 `<audio controls>` 风格割裂 | 全平台 |

---

## 三、事故清单（8 项 · 引以为戒）

### 🔴 P1 — 必须真机验，模拟器会骗人

| # | 事故名 | 根因一句话 | 红线 |
|---|--------|------------|------|
| **1** | **Tab Compare 进不去** | `out-in` + 无 keep-alive → 每次拆/挂 Hub **40 格棋盘** | Tab 禁止 `out-in` 卸大 DOM；须 `keep-alive` |
| **2** | **Setup 返回点不动** | 子页在 TabLayout **外** → 离子页 **整棵 TabLayout 卸载** | `App.vue` 必须 `keep-alive` 缓存 `TabLayout` |
| **3** | **全程发烫** | 功能页仍跑 ambient **8 路 blur 无限动画** | splash/welcome 外 **ambient 必须静化** |

### 🟠 P2 — 真机交互与层叠

| # | 事故名 | 根因一句话 | 红线 |
|---|--------|------------|------|
| **4** | **挑战选图被挡** | `media-sheet` z-index **130 < event-veil 140** | `--dnmrl-z-media`(200) **>** event(140) |
| **5** | **弹层残留挡点击** | Teleport picker/sheet 离开页未关 | 缓存页须 `onDeactivated` 关弹层 |
| **6** | **Live 首进偏重** | BoardLive 一次性 mount + 同步 `hydrate()` | 重页 `hydrate` 延后 `rAF` |

### 🟡 P3 — 合成与加载放大器

| # | 事故名 | 根因一句话 | 红线 |
|---|--------|------------|------|
| **7** | **滚动发黏** | Dock / TopBar / 遮罩 **backdrop-filter** | 改实色渐变，禁大面积毛玻璃 |
| **8** | **冷启动像进不去** | CDN monolith ~450KB + 12s 超时竞态 + -999 | 见编组 B/G CDN 项；与 Tab 卡顿 **叠加** |

---

## 四、架构根因（为什么 Agent 产包容易踩）

```
┌─────────────────────────────────────────────────────────┐
│  uupm / preview 鼓励「游戏风 ambient + 毛玻璃 + 过渡动效」   │
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│  WKWebView：blur 动画 = 持续 GPU；真机还会热降频          │
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│  Vue 默认路由：子页与 TabLayout 平级 → 子页进出 = Tab 全毁  │
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│  Hub 预览 40 tile × SVG：单次 mount/unmount = 主线程尖峰   │
└─────────────────────────────────────────────────────────┘
```

**教训**：桌面模拟器 GPU/热管理余量大，**「能跑」≠「能提审」**；带棋盘/多 Tab 的 H5 壳 **必须走编组 K 真机路径**。

---

## 五、修复摘要（Rolioo 已落地）

| 层级 | 措施 |
|------|------|
| H5 路由 | Tab `keep-alive`；`App.vue` 缓存 `TabLayout`；`Hub.onActivated` |
| GPU | 功能页 ambient 静化；Dock/TopBar 去 backdrop |
| 层叠 | `--dnmrl-z-media: 200`；`onDeactivated` 清弹层 |
| 风味 | `AudioPlayer` 替代 `<audio controls>` |
| 流水线 | `h5_perf_audit` + `h5_deflavor` 禁 audio controls；《H5壳WKWebView性能与层叠规范》 |

---

## 六、防御（以后加工必做）

| 防线 | 落点 |
|------|------|
| **编组 K** | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]] — **真机 8 项勾选** |
| Gate | `h5_perf_audit` 软警告 · `dev.h5.gate` |
| 规范 | `h5-shell-pipeline/docs/H5壳WKWebView性能与层叠规范.md` |
| pitfalls | [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]] |

**铁律（加工前默念）**：

1. 模拟器 Tab 流畅 **不算过关**
2. 有大棋盘 / 多 Tab → **必有双层 keep-alive**
3. 功能页 **ambient 不许无限 blur 转**
4. Teleport 弹层 **media 最高 z**
5. 子页返回 Hub **3 秒内必须能点**

---

## 七、关联提交（Rolioo-Swift · 20260714）

- `c48182e` perf(h5): Tab/子页 keep-alive、ambient 静化与弹层清理
- `d5997e0` feat(h5): 自定义 AudioPlayer
- `97e191d` fix(ios): CDN 加载与 -999

---

## 导航

- checklist：**[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]]**
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Rolioo/会话-Rolioo-WKWebView性能与风味-20260714]]
- 上级：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
