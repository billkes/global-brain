# h5_shell 去风味交互 pitfalls（20260707）

> 从 Pawioo Simulator 验收提炼，适用于所有 `h5_shell` 包。

## 1. 列表行 title + sub 用 `<span>` 必须纵向 flex

| 项 | 说明 |
|----|------|
| **现象** | Tools / Journal 行标题与副标题挤同一行 |
| **根因** | `<span>` inline；容器只有 `flex:1; min-width:0` 无 column |
| **修复** | 文本容器加 `display:flex; flex-direction:column; gap:2px` |
| **参照** | 已正确：`.{prefix}-home-entry-text`、`.{prefix}-household-chart-text` |

## 2. veil-panel 禁止 stopPropagation

| 项 | 说明 |
|----|------|
| **现象** | 弹窗内关闭 / Apply / chip 全部无响应 |
| **根因** | panel `onclick="event.stopPropagation()"` 阻断 `#root` 点击委托 |
| **修复** | 移除 stopPropagation；backdrop 误关用 `overlayDismissBlocked(ev, panelSel, closeSel)` |
| **替代** | 须保留 panel stopPropagation 时：`#root` 点击委托改 **capture: true**（Stoioo Filter X/Reset 20260708） |
| **参照** | Legal modal 无 stopPropagation，仅 outer veil 带 `data-action=legal-close` |

### §2 补充案例：portal 挂 body 时更不能依赖 root 委托

| 项 | 说明 |
|----|------|
| **现象** | 内购 Store 弹层出现右上角 X 与底部 Close，但两个关闭按钮都无响应，系统返回也不关闭 |
| **根因** | Store 通过 `showPortal()` 挂到 `document.body`，点击委托最初只绑定 `#root`；二次修复又给 sheet 加 `onclick="event.stopPropagation()"`，导致 portal 级委托也收不到事件 |
| **修复** | 给 portal 自身绑定 `store-close` / `purchase`；遮罩关闭用 `ev.target === scrim` 判定；删除 sheet inline stopPropagation 和重复 Close；打开时 `history.pushState`，`popstate` 关闭 portal |
| **案例** | Naiioo `zsnar_core.js`（20260708）· [[cursor-ios-batch-Naiioo-内购弹层关闭与视觉重构-20260708]] · Stoioo Filter `#root` capture 委托 · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Filter弹窗Gavel美化-20260708]] |

## 3. blockFastDoubleTap 不可绑 touchstart

| 项 | 说明 |
|----|------|
| **现象** | **全局点击失效**（Simulator / 真机） |
| **根因** | touchstart 更新 `lastTouch` 后，同次点击的 touchend 必 ≤320ms → `preventDefault` → 无 synthesized click |
| **修复** | 仅监听 **touchend**；比较**连续两次 touchend** 间隔 |
| **禁止** | `entry.htm` 引入 eruda / 任何缺失 debug 脚本 |

## 4. WKWebView 键盘 accessory 条（iOS 壳）

| 项 | 说明 |
|----|------|
| **现象** | 聚焦 input 底部出现 prev/next/done 原生灰条 |
| **根因** | WKWebView 默认 form navigation accessory |
| **修复** | 启动时 swizzle `WKContentView.inputAccessoryView` → `nil`（`{Prefix}WebViewDeflavor`） |
| **兜底** | `WKWebView.init` swizzle 内再次 strip + 遍历子视图 patch 含 `ContentView` 的 WebKit 私有类（防 WebKit 晚加载） |
| **注意** | 需 **rebuild iOS** |
| **案例** | Naiioo `ZsnarWebViewDeflavor.swift`（20260708）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-WKWebView键盘accessory去风味-20260708]] |

**双击放大镜**（H5 CSS 仍出现时）：见 [[h5-wkwebview-双击放大镜-pitfalls-20260707]] — H5 CSS + entry 守卫 + 禁 double-tap 手势 + Flutter `enableZoom(false)`；**禁止**全局 `isTextInteractionEnabled=false`（阻断 input 键盘）。

## 5. 空态插图居中

| 项 | 说明 |
|----|------|
| **现象** | 空态 card 内 PNG 偏左（用户说「没居中」常指**插图**而非整卡） |
| **根因** | 页面级 `.c-paaow-empty-img-wrap { margin: 0 auto }` 被 **页面/模块专用选择器** 覆盖为仅 `margin-bottom`（Pawioo Journal：`c-paaow-journal-empty-card .c-paaow-empty-img-wrap`） |
| **修复** | 专用规则须保留 `margin: 0 auto` + `align-self: center`；img 加 `object-fit: contain; object-position: center` |
| **勿混淆** | card 垂直居中（page flex / absolute inset）与插图水平居中是不同层；改前先确认用户指哪一层 |
| **案例** | Pawioo Journal 20260707 · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Journal空态插图水平居中-20260707]] |

## 6. pickImage 回调须刷新 UI（Bridge B01）

| 项 | 说明 |
|----|------|
| **现象** | 相册/相机选图后页面无变化，用户以为失败 |
| **根因** | 回调仅写 `editState.*PhotoPath`，未更新 `<img src>`、无 snack |
| **修复** | 回调内 DOM 局部更新预览（`bridge.mediaUrl(path)`）；`mediaPort` 未就绪时 `getDeviceInfo` 重试；snack 确认 |
| **禁止** | 为刷新预览 full `router.dispatch()`（清空已填表单字段） |
| **参照** | Pawioo `refreshComfortPhotoPreview` · `paaow_render.js`（20260707） |

### §6 补充：has-photo 须保留换图入口

| 项 | 说明 |
|----|------|
| **现象** | 选图后预览显示，但无法更换或删除 |
| **根因** | `.c-{prefix}-media-picker--has-photo .c-{prefix}-media-picker__trigger { display: none }` 隐藏唯一 `pick-photo` 入口；预览 `<img>` 无 `data-action` |
| **修复** | 有图时 trigger 改紧凑样式（非隐藏）；文案 **Change Photo**；预览加 `data-action="pick-photo"`；`updatePhotoPreview` 同步 `_zsnarDefaultLabel` 防 loading 回退 |
| **案例** | Naiioo S06（20260708）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-S06-SaveReference草稿清理与换图-20260708]] |

### §6 补充：pickImage busy 锁防连点 Bridge

| 项 | 说明 |
|----|------|
| **现象** | 连点 Scene snap / Library 触发多次 `bridgeCall('pickImage')`；或 picker 未关又开第二次 |
| **根因** | 无布尔锁；Bridge 异步期间按钮仍可点 |
| **修复** | 模块级 `refPickBusy` / `pickPhotoBusy`；`setBusy(on, label)` → `disabled` + `aria-busy` + `showBarrier`；`.finally()` 清锁；用户取消（`E101`）静默 |
| **案例** | Stoioo `refPickBusy` · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ReferenceCard美化与拍照防二次点击-20260708]] · Naiioo `pickPhotoBusy` · Pawioo 选图回调刷新（§6 主条） |

## 13. 表单草稿 saveDraft 须对称重置

| 项 | 说明 |
|----|------|
| **现象** | 表单提交成功或再次进入同页时，上次的 salon / photo / wheel 选择仍显示 |
| **根因** | 模块级 `saveDraft` / `sessionDraft` 仅在部分流程重置（如 `submitCreateSession` 有、`submitSaveRef` 无）；进入页未 `reset*Draft()` |
| **修复** | 提供 `resetSaveDraft()`（或等价）；**进入表单路由前** + **提交成功后** 各重置一次；勿用 full `router.dispatch()` 代替 |
| **参照** | Naiioo `saveDraft`（20260708）· Pawioo / Stoioo 同类 session 草稿模式 |
| **案例** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-S06-SaveReference草稿清理与换图-20260708]] |

## 7. blockFastDoubleTap 须排除可交互节点

| 项 | 说明 |
|----|------|
| **现象** | 内购 hex/ticket、列表按钮在滚动或跳转后短时内点击无反应 |
| **根因** | 全局 `touchend` capture 里对连续 touchend ≤320ms 做 `preventDefault`，误伤紧随 scroll/导航后的商品点击 |
| **修复 A** | `isInteractiveTap(el)`：`button, a, [data-product], [data-route], [data-action]…` 直接 return，不 preventDefault |
| **修复 B** | 高价值购买控件用 **scroll-aware tap guard**（§10）在 `pointerup` 触发 `handleProduct` + `preventDefault`；**禁止**无条件 `touchend` 直接购买 |
| **参照** | Pawioo `paaow_entry.htm` · `bindStoreProductTapGuard`（20260707）

## 10. 内购商品 tile 滑动误触支付

| 项 | 说明 |
|----|------|
| **现象** | Coin Store hex/ticket 网格上滑动浏览时误拉起 App Store 购买 |
| **根因** | §7 fix B 曾用无条件 `[data-product] touchend` 兜底 click；tile 密度高，scroll 起手/落点落在 button 上 |
| **修复** | `bindStoreProductTapGuard`：`pointerdown` 记起点 + 滚动容器 `scrollTop`/`scrollLeft`；位移 >12px 或容器滚动 >3px → 不购买；仅 `pointerup` 确认 tap 后 `handleProduct` |
| **滚动容器** | 纵向 `#…-store-scroll`；横向 `.…-store-ticket-rail` |
| **防双触发** | `pointerup` 已处理时 `click` 用 `__…ProductTapHandled(pointerId)` 跳过 |
| **参照** | Pawioo `paaow_entry.htm`（20260707）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页滑动误触修复-20260707]] |

## 8. 点击按压反馈（CSS + pointer 双轨）

| 项 | 说明 |
|----|------|
| **现象** | 可点区域过于静态，用户不确定是否点中 |
| **根因** | 仅 `cursor:pointer` 无 `:active`/`transition`；iOS WKWebView 纯 `:active` 弱 |
| **修复 A** | `{prefix}_baseline.css` 加 `--{prefix}-tap-*` token；按钮/Tab/卡片/Chips 统一 `:active`（缩放 0.97–0.985 + brightness/background） |
| **修复 B** | `{prefix}_entry.htm` 在 `#root` 委托 `pointerdown` → `.u-{prefix}-tap-press`，与 `:active` 共用样式；`touchmove`/`pointerup` 清除 |
| **排除** | `button[disabled]`、`.{prefix}-settings-row--static`、`[data-empty="1"]` 占位按钮 |
| **参照** | Pawioo：`paaow_baseline.css` + `paaow_entry.htm`（20260707） |

## 9. SVG 饼/环图单切片 100% 不渲染

| 项 | 说明 |
|----|------|
| **现象** | 仅一条日志或单分类占 100% 时，饼图/donut 显示空白圆环，仅圆心数字或 beige 占位 |
| **根因** | SVG `path` + `A` 弧起终点重合时无法绘制 360°；非 donut 实心饼同理 |
| **修复 A（donut）** | `donutSeg`：span ≥ 2π−ε 时拆两段 180° 弧递归 |
| **修复 B（pie）** | 非 donut 满圆改用 `<circle cx cy r fill/>` |
| **修复 C（视觉）** | 多切片加 rad gap + 背景 track 环；颜色按 `CATEGORIES` 固定下标，勿用过滤后序号 |
| **缩略图** | Household 入口用 `{ donut: true }` mini ring，禁纯色圆占位 |
| **参照** | Pawioo `buildPieSvg` · `#/household/chart`（20260707）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-CategoryChart页面与入口美化-20260707]] |

## 11. 表单附件按钮行小屏横向溢出

| 项 | 说明 |
|----|------|
| **现象** | New Entry 等表单页窄屏出现整页横向滚动 |
| **根因** | `.{prefix}-form-media-row--attach` 三列 `grid` + secondary 按钮 `width: 100%` 与图标文案撑破列宽 |
| **修复** | 改 `flex-wrap`：Camera/Gallery `flex: 1 1 calc(50% - gap/2)`；Record `flex: 1 1 100%`；子项 `width: auto; min-width: 0` |
| **参照** | 同页 chip 行已用 `flex-wrap` · Pawioo `paaow_baseline.css`（20260707）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-NewEntry附件按钮小屏换行-20260707]] |

## 自检追加（§12 去风味）

- [ ] 无 `debug/eruda.js` 或等效调试 overlay 进 vault entry
- [ ] 任意列表/settings 行 title/sub 纵向堆叠
- [ ] overlay 内按钮可点且 backdrop 可关
- [ ] iOS 输入框无 accessory 条
- [ ] 主按钮 / Tab / 列表卡片 / Chip 按压有可见反馈（Simulator 验收）
- [ ] 内购页滑动浏览不误触购买（`bindStoreProductTapGuard` / §10）
- [ ] 表单附件按钮行窄屏无横向滚动（§11）
- [ ] 表单提交 / 再进入后无 saveDraft 残留（§13）
- [ ] media_picker 有图后仍可 Change Photo（§6 补充）
- [ ] 语音 Play 走 Bridge 且有播放/失败 snack（§14）
- [ ] 语音 Record 有 Stop 文案 + 计时递增 + 录完局部刷新（§15）

## 14. h5_shell 语音 Play 须优先 Bridge（禁 WKWebView HTML5 Audio 做主路径）

| 项 | 说明 |
|----|------|
| **现象** | 真机录完 voice memo，点 Play 无声音；无成功/失败反馈 |
| **根因** | `playVoiceMemo` 优先 `new Audio()` + `mediaUrl`（localhost mediaServe）；iOS WKWebView 常 `play()` resolve 但路由无声且不 fallback `playAudio`；壳侧录音后 AVAudioSession 未切扬声器 |
| **修复** | 有 `ZsnarBridge` 时直接 `bridgeCall('playAudio')`；Flutter 侧 `playAndRecord` + `defaultToSpeaker`、`DeviceFileSource(mimeType:'audio/mp4')`、停录校验 ≥512B；H5 catch 按 `err.code` snack |
| **案例** | Naiioo `zsnar_core.js` + `zsnar_nova_unit_anchor.dart`（20260708）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Session详情Photo与真机语音播放-20260708]] |
| **参照** | [[2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL]] |

## 15. h5_shell 语音 Record 须有录制态 UI（禁静默 toggle）

| 项 | 说明 |
|----|------|
| **现象** | 点 Record 无反馈；文案仍「90s max」；用户不知在录；再点才停；计时假死 0:00（Ordiio 类坑） |
| **根因** | `recording=true` 仅等 `startRecord` 回调；无 Stop 文案 / elapsed 定时器 / 局部 DOM |
| **修复** | 点击即 `setVoiceRecordingUi(true)`；1s 更新 `M:SS / max`；按钮 primary + Stop；失败 rollback；录完 **局部** `refreshVoiceMemoSlot` 禁 full dispatch |
| **差异化** | Stoioo：clue 卡 `--live` + 8 条竖条扫光；**非** Braoio 80px 红圆 / Naiioo 全屏 sheet |
| **案例** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-SessionDetail录音交互与底部padding-20260708]] |

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5去风味与交互修复-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5点击交互反馈优化-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-CategoryChart页面与入口美化-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页滑动误触修复-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-NewEntry附件按钮小屏换行-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-S06-SaveReference草稿清理与换图-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-SessionDetail录音交互与底部padding-20260708]]
- [[h5-wkwebview-双击放大镜-pitfalls-20260707]]
