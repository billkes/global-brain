# 会话沉淀 · Rolioo WKWebView 性能与风味

> 日期：20260714 · 工作区：`h5-shell-pipeline/output/Rolioo-Swift/Rolioo/`

## 现象

| 问题 | 设备 |
|------|------|
| Tab2 Compare 卡顿/进不去/发烫 | 模拟器轻、真机重 |
| Board setup 返回 Hub 点不动 | 真机 |
| 挑战内选图菜单在弹窗下层 | 真机截图确认 |
| `<audio controls>` 系统风味 | 全平台 |

## 根因与修复（H5）

| # | 根因 | 修复文件/要点 |
|---|------|----------------|
| 1 | ambient 无限动画 + blur | `ambient.css` 功能页静化 |
| 2 | Tab `out-in` + 无 keep-alive | `TabLayout.vue` |
| 3 | 子页卸载 TabLayout | `App.vue` keep-alive TabLayout |
| 4 | dock/topbar backdrop | `preview-tabs.css` / `global.css` 实色 |
| 5 | z-index media < event | `--dnmrl-z-media: 200` |
| 6 | 原生 audio | `AudioPlayer.vue` |
| 7 | Teleport 残留 | `onDeactivated` 各 View/组件 |
| 8 | Live hydrate 堵主线程 | `BoardLiveView` rAF |

## 流水线/checklist 反哺

- 新文档：`h5-shell-pipeline/docs/H5壳WKWebView性能与层叠规范.md`
- Gate：`h5_deflavor_audit` 禁 `<audio controls>`；`h5_perf_audit` 软警告
- Checklist：**编组 K** · 编组 E/G · 主 SKILL · 索引模版
- **事故报告**：[[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]]

## 产物

- `h5_site/rolioo/index.html` 多轮重打包（须上传 CDN）

## 导航

- pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]]
- CDN：[[1_项目/h5-shell-pipeline/_sessions/Rolioo/会话-Rolioo-CDN真机Load-timeout-20260714]]
- 上级：[[1_项目/h5-shell-pipeline/MOC-h5-shell-pipeline]]
