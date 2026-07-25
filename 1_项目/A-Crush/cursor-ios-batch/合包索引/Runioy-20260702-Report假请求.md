# Runioy Report concern 假请求（2026-07-02）

> 包：`Runioy-Flutter` · 前缀 `fapon` · 批次 87-0701  
> 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md` §Report concern 假请求

---

## 现象

| 项 | 表现 |
|----|------|
| 表单 | 含 **Contact email (optional)** 第三输入框 |
| 提交 | Submit 调 `mailto:` 跳转系统邮件 |
| 文案 | 页脚写「Your message opens in your mail app.» |

## 规范（第二大脑）

A 面举报页须：**无邮箱字段** + **假网络请求**（`Future.delayed(~1.2s)`），勿真实 mailto。见 `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX。

## 修复摘要

| 文件 | 改动 |
|------|------|
| `fapon_crest_report_gate.dart` | 去掉 `url_launcher` / mailto；`faponSubmitConcern` 仅 delay 1.2s 后 `return true` |
| `fapon_drift_report_form_layer.dart` | 删 `faponEmailCtrl` 与邮箱 `TextField`；页脚改 support team 文案；`faponSubmitting` 防重入 |
| `pubspec.yaml` | 移除未使用的 `url_launcher` |
| `test/pages/report_concern_form_test.dart` | 断言无邮箱字段；新增 mock 提交流程（loading → **Report sent**） |

## UX 范式

Runioy 采用 **范式 C**（见 `Flutter-ui-layout-pitfalls.md`）：

1. Subject + Message 非空 → Submit
2. `FaponHelmPillButton.faponLoading` + `CircularProgressIndicator`
3. 1.2s 后全页替换为成功 Scaffold（`Icons.check_circle_outline` + **Report sent** + OK pop）

与 Braoio 范式 B 不同：成功态为 **独立页面** 而非按钮变绿 + auto pop；与 Petloo 范式 A 不同：无 loading Dialog / SnackBar。

## 保留

- `FaponMerkLegalUrls.faponReportEmail` — 协议 MD 仍可引用 support 邮箱

## 验收

- `flutter test test/pages/report_concern_form_test.dart` → 2/2 pass
- 真机：无邮箱框；Submit 不跳邮件；loading → Report sent

## 沉淀

| 文档 | 章节 |
|------|------|
| `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` | §Report concern 假请求 UX（范式 C · Runioy 案例） |
| `2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` | §Report 假请求 widget test（成功态 B · 负向断言） |

## 关联

- Petloo：`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md` §Report concern 假请求（范式 A）
- Braoio：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md` §Report concern 假请求 + UI 精修（范式 B）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
