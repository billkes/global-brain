# Letioo — Store 内购 UI · Native 白屏 · Tab Dock（2026-07-16）

> 包：`output/Letioo-Swift/Letioo` · `h5_swift_shell` · Letter Brew  
> 会话焦点：编组 E 收尾、Coin Store 差异化 UI、Native 启动白屏、底部导航游戏化

## 结论摘要

| 主题 | 结果 |
|------|------|
| 编组 E 去风味 | `collect_h5_deflavor_violations` → **0 违规**；Settings 灰块根因是 PAGE-SCAFFOLD 空 + kit CSS 未进构建 |
| Coin Store | 从 Rolioo 式「Hero+双列+横滑」改为 **Tab 切换 + 票根列表 + 主推 deal**；装饰改为 **SVG 金币罐+吧台**，顶栏改 `Coin Store` 并加 padding |
| Native 白屏 | 浏览器正常、壳空白 → `main.ts` **`await initDictionary()` 阻塞 mount**；Native 只走 `readFile` 失败则整页不渲染 |
| TabBar | **悬浮 Brew Dock**（圆角浮岛、分 Tab 渐变激活、光晕）；用户要求去掉激活态 **底部圆点** |

## Coin Store 演进

1. **12d8b3b** — 游戏化 UI + `storeTapGuard`（IAP 横滑防误触）
2. **33d7d2e** — 吧台菜单布局（Standard / Brew deals Tab，分组票根，非 2 列网格）
3. **50829af / 5eba341** — 装饰从抽象钱袋 → 木质吧台+储币罐 → **SVG 插画 + 左右分栏余额**
4. 顶栏遮挡：缩短标题、`store-page` 额外 `padding-top` + `scroll-padding-top`

参考对照：`Rolioo` Store 为 wallet 横排 + 2 列 pack + promo rail — Letioo 刻意 **不同信息架构**。

## Native 白屏（浏览器可开）

### 现象

- Safari / Chrome 打开 Vite dev 正常
- iOS WKWebView 仅见 `--gcurc-bg` ambient，无 Splash / Tab

### 根因

```ts
// 修复前 main.ts
await initDictionary();
createApp(App).use(router).mount('#app');
```

- 浏览器：`initDictionary` → `fetch('/assets/img/letioo_dict.json')`（Vite middleware）✅
- Native：`__letiooNative=true` → 仅 Bridge `readFile`；dev 壳加载 `http://LAN:5174/` 时 bundle 路径可能失败 → **throw / hang → 永不 mount**

### 修复（ca5351a）

1. **先 mount UI**，`void initDictionary()` 后台加载
2. Native `readFile` 失败且页面为 `http(s)` → **回退 fetch**（与浏览器一致）
3. `readFile` **12s 超时**；仍失败 → **20 词 fallback**，Mix 可玩

### 运维提醒

- 产线/离线单文件 H5 须保证 `letioo_dict.json` 在 `fsgn_seed_bundle_ll/` 且 **Xcode 资源已打进包**
- Dev 壳：`UzbShellConfigKo.ovxxh5EntryUrlFr` 指向本机 Vite，需 **`npm run dev` 常驻**

## 编组 E 相关修复（同批）

| 问题 | 修复 |
|------|------|
| Settings 行像 iOS 原生灰 `button` | kit 原子类 + Settings PAGE-SCAFFOLD + `index.html` SVG sprite |
| Mix 顶栏金币 pill vs ⚙ 高度不齐 | 两者 `height/min-height: 40px`，`appbar-right` 垂直居中 |
| Store/Mix 裸 button | `appearance: none` + clay / kit 类 |

## TabBar — Brew Dock

- **e981730**：全圆角浮岛 dock、顶栏金币高光、Mix/Book/Daily/Studio **分色激活渐变**、图标光晕上浮
- **8726016**：移除激活态底部 **pip 圆点**（用户明确要求）

样式位置：`h5/src/styles/game-ui.css` · `TabBar.vue`（`data-tab` + 内联 SVG 图标）

## 关键提交（Letioo-Swift，节选）

| Commit | 说明 |
|--------|------|
| `25d4a8a` / `4f3cd0d` | 编组 E 去风味 · Settings scaffold |
| `68c9e19` | Mix 顶栏 pill 与设置按钮等高 |
| `12d8b3b` → `5eba341` | Store 游戏 UI 迭代 |
| `ca5351a` | Native 白屏 — 异步词典 |
| `e981730` / `8726016` | Tab Brew Dock · 去 pip |

## 待办 / 未在本会话关闭

- [ ] 产线 Resolver 若仍硬编码 dev URL，上架前需切 bundled `h5_site`
- [ ] Store 装饰若仍不够「游戏感」，可改为与 Mix 一致的 **高脚酒杯 + 金币** SVG
- [ ] `initDictionary` 阻塞模式：其他包（Meowio 等）审计 `main.ts` 是否同类

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 顶栏遮挡：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- 编组 E：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组E-H5去风味/SKILL]]
- 编组 C IAP：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组C-IAP壳侧/SKILL]]
