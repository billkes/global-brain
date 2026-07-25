---
name: check-flutter-transparent-shell-black
description: >-
  A 面研发 check 第 9 步：检测并修复单个 Flutter 工程主壳 Tab 页「黑屏 / 文字看不清」问题。
  典型表现：AppBar 与 BottomNav 正常浅色，中间内容区发黑、深色字叠黑底几乎不可读；
  根因多为 Get.off 进主壳后丢失 GlobalBackground 的 surface 底色，透明 Scaffold 透出路由黑底，
  0.07 纹理图在纯黑底上不可见。当用户提到「黑屏」「Tab 中间发黑」「透明壳黑屏」
  「GlobalBackground」「TrgiuGlobalBackground」「Get.off 丢背景」「文字对比度差」时使用。
---

# 09 Flutter 透明壳黑屏

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 `Flutter UI规范.md` §7 Global Background Root、`暗黑模式与对比度规范.md` 黑底灰字禁止组合同属 UI 运行时类问题。

## 现象（Gloioo 真案例）

| 区域 | 表现 |
|------|------|
| AppBar / BottomNav | 正常浅色（`surface` token） |
| Tab 主体 | **近黑大块**，像「黑屏」 |
| 文案 | 深色字叠黑底，对比度极差，几乎看不清 |
| 背景纹理 | 底部应有 grain 纹理图，**完全看不见** |
| 按钮 / 图标 | 渐变按钮、主色图标仍正常 |

空状态页、首页 Tab、IndexedStack 第一个 Tab 最常见；**不是**整 App 崩溃，而是**仅透明 body 区域**发黑。

## 根因

1. **根背景只包在 splash/home，主壳跳转后丢失**
   - `GetMaterialApp(home: GlobalBackground(child: Splash))`
   - `Get.off(() => ShellNavigator())` 替换路由后，**Shell 不再处于 GlobalBackground 子树**
2. **主壳 + 各 Tab 使用透明 Scaffold**
   - `Scaffold(backgroundColor: Colors.transparent)` 叠在 `Stack` 上
   - 无底层 `ColoredBox(color: colorScheme.surface)` 时，透明区域透出 **Get 路由默认黑底**
3. **纹理图 opacity 0.07 依赖 surface 底色**
   - `Opacity(0.07, Image.asset(grain))` 在 cream surface 上可见
   - 在纯黑底上肉眼不可见，用户误以为「背景图没加载」
4. **易误判**
   - 不是暗黑模式 token 配错（AppBar 仍是浅色）
   - 不是图片 asset 缺失（hero 图、按钮仍正常）
   - 不是 IndexedStack 叠 Tab 互相遮挡

## 硬性规范

| 禁止 | 必须 |
|------|------|
| 主壳 `Stack` 仅 grain + 透明 Scaffold，无 surface 底色 | 主壳 **一次性** 包 `GlobalBackground`，或 `Stack` 最底层 `ColoredBox(color: colorScheme.surface)` |
| 只在 `home:` splash 包 GlobalBackground，Shell 裸跳 | GlobalBackground 放在 **Shell 根**（与 UI 规范 §7 一致：根背景只在 shell 一次，不在各 Tab 重复） |
| 各 Tab 各自铺全屏背景图 | Tab 保持 `backgroundColor: Colors.transparent`，底色由 Shell 统一提供 |
| 黑底上继续用浅色模式的 `onSurface` 深色字 | 修底色后沿用 Theme token；若仍叠图需 scrim + 浅色字 |

## 检测

### Step 1: 定位主壳 Navigator

```bash
rg -l 'IndexedStack' <项目>/lib --glob '*.dart' | xargs rg -l 'BottomNavigationBar|NavigationBar' 2>/dev/null
```

典型路径：`lib/**/tr_shell_navigator*.dart`、`*_shell*.dart`、`*_main_nav*.dart`。

### Step 2: 透明壳 + 缺 surface 底色

```bash
rg -n 'backgroundColor:\s*Colors\.transparent' <项目>/lib --glob '*.dart'
rg -n 'TrgiuGlobalBackground|GlobalBackground' <项目>/lib --glob '*.dart'
rg -n 'colorScheme\.surface' <项目>/lib --glob '*shell*.dart'
```

| 情况 | 判定 |
|------|------|
| Shell 有 `IndexedStack` + 透明 Scaffold，**无** GlobalBackground / surface ColoredBox | ❌ |
| Shell 已 `GlobalBackground(child: Stack(...))` 或 Stack 首层 surface ColoredBox | ✅ |
| 仅 splash/home 有 GlobalBackground，Shell 文件内无 | ❌ |
| 无 BottomNav 主壳（单页 App） | **N/A** |

### Step 3: 自动校验（推荐）

```bash
python3 scripts/audit_shell_background.py <项目>
```

脚本路径：本技能目录 `09-Flutter透明壳黑屏/scripts/audit_shell_background.py`。退出码：`0`=通过或 N/A，`1`=有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| 主壳缺 surface 底色 | N | shell 文件:行号 |
| Tab 透明 Scaffold | M | 正常，需 Shell 提供底色 |
```

无问题 → ✅ 通过。

## 修复

1. **在主壳根包 GlobalBackground**（推荐，与批次 scaffold 一致）：

   ```dart
   @override
   Widget build(BuildContext context) {
     return TrgiuGlobalBackground( // 或本包等价 GlobalBackground widget
       child: Stack(
         fit: StackFit.expand,
         children: [
           Opacity(
             opacity: 0.07,
             child: TrgiuImageBox.asset(
               TrAssetRoutesIu.trRootGrainIu,
               fit: BoxFit.cover,
               fallbackColor: Theme.of(context).colorScheme.surface,
             ),
           ),
           Scaffold(
             backgroundColor: Colors.transparent,
             body: IndexedStack(index: _tabIndex, children: _pages),
             bottomNavigationBar: ...,
           ),
         ],
       ),
     );
   }
   ```

2. **等价写法**（无 GlobalBackground widget 时）：在 `Stack` **第一个 child** 加：

   ```dart
   ColoredBox(color: Theme.of(context).colorScheme.surface),
   ```

3. **不要**在每个 Tab 页重复铺 grain；Tab 保持透明 Scaffold 即可。

4. **验证**：

   ```bash
   python3 scripts/audit_shell_background.py <项目>
   flutter analyze <项目>/lib
   ```

   模拟器/真机：进入主壳首个 Tab → 主体应为 cream/surface 色 +  faint 纹理，文案清晰可读。

## 提交信息

```
fix(ui): 修复主壳 Tab 透明 Scaffold 黑屏

- 主壳 Stack 外包 GlobalBackground，补 surface 底色
- grain 纹理 fallbackColor 使用 colorScheme.surface
- 透明 Tab body 不再透出路由黑底
```

## 常见模式（参考）

| 模式 | 处理 |
|------|------|
| `Get.off(() => Shell())` 从 splash/welcome 进主壳 | 在 **Shell.build** 内包 GlobalBackground，不必改每条 Get.off |
| GetX + `home: GlobalBackground(child: Splash)` | Shell 必须自包含底色，不能依赖 home 外层 |
| MaterialApp `themeMode: ThemeMode.system` | 修底色后 light/dark 均用 `colorScheme.surface`，勿硬编码 |
| 用户说「底部应有背景图」 | 先修 surface 底色，0.07 grain 才会显现 |
| push 的子页（表单/详情）不透明 Scaffold | 不在本步范围，它们用 theme.scaffoldBackgroundColor |
| **`Navigator.push` 子页仍用透明 Scaffold** | ❌ 须包 **GlobalBackground**（Quotoo 详情/Desk 子页）；与 Tab 黑屏同族，见 `Flutter-ui-layout-pitfalls.md` §push 子页 |
| **MaterialApp `onGenerateRoute` Boot/Welcome 裸跳** | ❌ Splash/Welcome/Legal/Store 须 `RouteMap.faponPageRoute`；勿假设只有 Tab 会黑屏（Runioy 2026-07-02） |
| **push 仍用裸 `MaterialPageRoute`** | ❌ 统一改 `RouteMap.faponPageRoute(Child())`；home Tab Shell 若自含 `ColoredBox+grain` 可除外 |

## 案例：87-0706 四包 Tab shell 缺 GlobalBackground

| 包 | 文件 | audit |
|----|------|-------|
| Nailoo | `lib/.../nauji_tab_uj_shell.dart` | `audit_shell_background.py` fail · shell_background |
| Swaioo | `lib/.../swuva_tab_uv_shell.dart` | 同上 |
| Paiooi | — | audit 8/8（对照） |

**修复**：Tab 主壳根 `GlobalBackground(child: Stack(...))` + 子 Tab `Scaffold(backgroundColor: Colors.transparent)`；勿在各 Tab 页重复铺 grain。

**来源**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]] · 范式见 `Flutter-ui-layout-pitfalls.md` §GlobalBackground

## 附加资源

- 校验脚本：[scripts/audit_shell_background.py](scripts/audit_shell_background.py)
- UI 规范：`cursor-ios-batch/output/<批次>/<包>/Flutter UI规范.md` §7 Global Background Root
- 对比度规范：`<项目>/暗黑模式与对比度规范.md` §三 禁止组合
- Gloioo 修复文件示例：`tr_shell_navigator_iu.dart`
- Runioy MaterialApp 路由包装示例：`fapon_crest_route_map.dart` · `fapon_global_background.dart`（2026-07-02）

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
