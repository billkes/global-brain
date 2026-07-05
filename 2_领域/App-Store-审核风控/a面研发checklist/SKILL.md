---
name: a-side-dev-checklist
description: >-
  A 面 Flutter 研发交付前的标准 check 流程编排技能。按顺序对**单个** A 面 Flutter 工程执行各项检查，
  列出结果让用户选择需要修复的项，每项修复前确认仓库干净，修复后单独 commit。
  当用户提到「A 面研发 check」「A 面 checklist」「Flutter A 面交付检查」「跑 A 面 check」时使用。
  第 1 步「移除 DEBUG 角标」亦可在用户单独提到 debugShowCheckedModeBanner / 右上角 DEBUG 时执行。
  第 5 步「演示 mock」亦可在用户单独提到 demo_mock / 上架截图占位 / import_demo 多开 时执行，不必跑完全部 check。
  第 6 步「对话框输入框」亦可在用户单独提到弹窗红屏 / TextEditingController disposed 时执行。
  第 7 步「内购 loading」亦可在用户单独提到内购无限转圈 / purchase loader 不消失时执行。
  第 8 步「录音回放」亦可在用户单独提到录音无法播放 / 录完听不了 / voice memo 时执行。
  第 9 步「透明壳黑屏」亦可在用户单独提到 Tab 黑屏 / 中间发黑 / GlobalBackground / 文字对比度差 时执行。
---

# A 面研发 Checklist

## 项目目录约定（AI 必须先识别）

| 占位 | 路径 | 用途 |
|------|------|------|
| `<项目>` | 含 `pubspec.yaml` 的 Flutter 工程根 | **当前工作目录**，如 `Reioyy-Flutter/Reioyy/` |
| `<ios>` | `<项目>/ios` | Podfile、Runner、Info.plist |
| `<lib>` | `<项目>/lib` | Dart 业务代码 |

**一次只处理一个 `<项目>`。** 不要在一次对话里批量改多个无关工程。

**示例**（Reioyy）：
- `<项目>` = `cursor-ios-batch/output/.../Reioyy-Flutter/Reioyy/`

**所有命令均默认相对路径基于 `<项目>` 目录。**

---

## 子技能索引

按顺序执行，每个子技能均含**检测 / 修复 / 提交信息**三段。详情读对应 `SKILL.md`。

| # | 子技能 | 路径 |
|---|--------|------|
| 1 | Flutter 移除 DEBUG 角标 | `01-Flutter移除debug角标/SKILL.md` |
| 2 | Flutter 权限运行时 | `02-Flutter权限运行时/SKILL.md` |
| 3 | Flutter 图片资源对齐 | `03-Flutter图片资源对齐/SKILL.md` |
| 4 | Flutter 协议链接 | `04-Flutter协议链接/SKILL.md` |
| 5 | Flutter 演示 mock（截图/自测/模拟器导入） | `05-Flutter演示mock/SKILL.md` |
| 6 | Flutter 对话框输入框 | `06-Flutter对话框输入框/SKILL.md` |
| 7 | Flutter 内购 loading | `07-Flutter内购loading/SKILL.md` |
| 8 | Flutter 录音回放 | `08-Flutter录音回放/SKILL.md` |
| 9 | Flutter 透明壳黑屏 | `09-Flutter透明壳黑屏/SKILL.md` |

第 5 步为**演示专用**：全量 A 面 check 时若无截图需求可标 **N/A**；用户要灌 mock / 截审核图时单独执行。

---

## 批次共性修复模式（20260626 四包：Nibioy / Annioo / Slidoo / Quotoo）

四包 A 面 check 高频项与统一修法（详情见各子技能）：

| # | 子技能 | 共性现象 | 共性修复 |
|---|--------|----------|----------|
| 1 | DEBUG 角标 | 右上角 DEBUG 条 | 根 `MaterialApp` / `GetMaterialApp` 显式 `debugShowCheckedModeBanner: false`（GetX 包脚本可能误报，以代码为准） |
| 2 | 权限运行时 | 相机/相册/麦克风 request 不弹窗 | Podfile `PERMISSION_CAMERA/MICROPHONE/PHOTOS=1` + `pod install`；相册选图接受 **`isLimited`** |
| 3 | 图片资源 | 占位图 / MISSING / UNUSED 误报 | Agent GenerateImage 替换；路径以 **lib 实际引用** 为准；`${surfaceRoot}` 拼接路径勿当 UNUSED |
| 4 | 协议链接 | 本地 md 协议 | HTTPS + `legal_urls` + WebView（四包已切在线）；**填 URL 后真机仍崩** → `2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md` |
| 5 | demo_mock | import 后 App 仍空态 | ① prefs key **`flutter.<key>`**；② import 前 **`simctl terminate`**、写 plist 后 **`killall cfprefsd`**；③ **Simulator 图标冷启动**（禁 Hot Restart / import 后再 `flutter run`） |
| 7 | 内购 loading | 取消/失败 loader 卡住；query 空列表 | `onStateChanged` 关 loader；catch **`storekit2_purchase_cancelled`**；StoreKit 失败仍展示本地 catalog |
| 8 | 录音回放 | 录完播不出 | `audioplayers` 替代 `video_player`；直写路径 + 停录 size 校验 |

跨步 UI / 导出踩坑见 `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md`（含 Promo badge、Warm Pad、Theme pack）、`Flutter-widget-rasterize-export.md`；IAP Row 按钮见 `Flutter-iap-storekit-pitfalls.md`。

---

## 执行流程（AI 必须严格遵循）

### 阶段 A：检测

按 1 → N 顺序依次执行每个子技能的「检测」部分。**只检测，不修复**。

### 阶段 B：汇总结果

输出一张结果表，**不要长篇解释**：

```
| # | 项目 | 状态 |
|---|------|------|
| 1 | Flutter 移除 DEBUG 角标 | ✅/❌/N/A |
```

紧接一句话：**"请告诉我要修复哪几项（输入编号，多项用逗号或空格）。"**

### 阶段 C：修复（用户每选一项执行一次）

对用户选中的每一项，**顺序处理**：

1. **检查仓库干净**：
   ```bash
   git -C <项目> status --porcelain
   ```
   非空 → 中止本项修复，告知用户："仓库有未提交变更，请先 commit/stash，再继续修复 #N"。
2. **读对应子技能 SKILL.md 的「修复」**，执行步骤。
3. **commit**：用该子技能「提交信息」段的模板，必要时按本次实际情况填空：
   ```bash
   git -C <项目> add <改动文件>
   git -C <项目> commit -m "<子技能 commit message>"
   ```
4. 一句话汇报：`✅ #N <项目> 已修复并提交：<commit hash>`。
5. 处理下一项。

**严禁一次 commit 多项修复。** 每项独立 commit，便于回滚审查。

---

## 回复风格约束

- **最简**：表格、命令、一句话结论；不写说明性段落、不解释背景。
- **不长篇大论**：每个阶段输出 ≤ 必要表格 + 一句下一步指令。
- **扫描时主动排除**：`Pods/`、`build/`、`DerivedData/`、`Flutter/ephemeral/`。
- B 面合包 A+B 合并后的 plist / Podfile 静态对齐见 `b面合并checklist/01-权限配置/SKILL.md`，与本 checklist 职责不同。

---

## 启动模板

用户说「跑 A 面 check」/「check 这个 Flutter 项目」/「A 面 checklist」时，先用一句话确认目标：

```
目标项目：<路径>
是否开始检测？(y/n)
```

确认后进入阶段 A。

## Obsidian 子技能链

- [[2_领域/App-Store-审核风控/a面研发checklist/01-Flutter移除debug角标/SKILL|1. Flutter移除debug角标]]
- [[2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL|2. Flutter权限运行时]]
- [[2_领域/App-Store-审核风控/a面研发checklist/03-Flutter图片资源对齐/SKILL|3. Flutter图片资源对齐]]
- [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL|4. Flutter协议链接]]
- [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL|5. Flutter演示mock]]
- [[2_领域/App-Store-审核风控/a面研发checklist/06-Flutter对话框输入框/SKILL|6. Flutter对话框输入框]]
- [[2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL|7. Flutter内购loading]]
- [[2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL|8. Flutter录音回放]]
- [[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL|9. Flutter透明壳黑屏]]

- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]

## 导航
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
