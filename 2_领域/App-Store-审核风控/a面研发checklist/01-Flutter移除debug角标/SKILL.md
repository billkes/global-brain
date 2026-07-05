---
name: check-flutter-debug-banner
description: >-
  A 面研发 check 第 1 步：检测并修复单个 Flutter 工程右上角 DEBUG 角标未关闭问题。
  根 MaterialApp 须显式设置 debugShowCheckedModeBanner: false，避免 Debug 运行与截图出现红色 DEBUG 条。
  当用户提到「移除 debug」「DEBUG 角标」「debugShowCheckedModeBanner」「右上角 DEBUG」时使用。
---

# 01 Flutter 移除 DEBUG 角标

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

Flutter Debug 模式下，根 `MaterialApp` 默认在右上角显示红色 **DEBUG** 斜角条。Release 构建虽默认不显示，但产品要求 **显式关闭**，避免开发截图、内测包暴露调试标识。

## 检测

### Step 1: 定位根 MaterialApp

```bash
rg -l 'MaterialApp\s*\(' <项目>/lib --glob '*.dart'
```

典型路径：`lib/{prefix}_{name}/{prefix}_app.dart`（或本包等价根 widget 文件）。

### Step 2: 检查 debugShowCheckedModeBanner

```bash
rg -n 'debugShowCheckedModeBanner' <项目>/lib --glob '*.dart'
```

| 情况 | 判定 |
|------|------|
| 根 `MaterialApp` **无** `debugShowCheckedModeBanner: false` | ❌ |
| 设为 `true` 或缺省 | ❌ |
| 已显式 `debugShowCheckedModeBanner: false` | ✅ |

### Step 3: 自动校验（推荐）

```bash
python3 scripts/audit_debug_banner.py <项目>
```

见 [scripts/audit_debug_banner.py](scripts/audit_debug_banner.py)。退出码：`0`=已关闭，`1`=仍有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| 未关闭 DEBUG 角标 | N | 根 MaterialApp 缺 debugShowCheckedModeBanner: false |
```

无问题 → ✅ 通过。

## 修复

1. 在根 widget 的 `MaterialApp(` 内、`title:` 附近追加：

   ```dart
   debugShowCheckedModeBanner: false,
   ```

2. 若项目有多个 `MaterialApp`（如测试 helper），**仅根 App 入口**必须关闭；测试 `pump_helpers` 可保持默认。

3. **验证**：

   ```bash
   python3 scripts/audit_debug_banner.py <项目>
   ```

   Debug 模式热重启后，右上角不应再出现 DEBUG 条。

## 提交信息

```
fix(ui): 关闭 MaterialApp DEBUG 角标

- 根 MaterialApp 设置 debugShowCheckedModeBanner: false
```

## 常见模式（参考）

| 模式 | 处理 |
|------|------|
| `BlocProvider` 包裹 `MaterialApp` | 写在 `MaterialApp` 内，与 `title` 同级 |
| 根 widget 为 `StatefulWidget`（Reioyy） | 同上，在 `build` 返回的 `MaterialApp` 内 |
| 根 widget 为 `StatelessWidget`（Vinioo/Claiyy） | 同上 |
| 仅 Reioyy 已配置、其余缺省 | 各包独立修复，不共用 helper |
| 根 widget 为 **GetMaterialApp** | `audit_debug_banner.py` 可能只扫 `MaterialApp(` → **误报**；代码已设 `debugShowCheckedModeBanner: false` 即 ✅，不必强行改回 `MaterialApp` |

## 附加资源

- 校验脚本：[scripts/audit_debug_banner.py](scripts/audit_debug_banner.py)
- 产品要求：`<项目>/工具包Flutter产品要求.md` §发布构建关闭 debugShowCheckedModeBanner

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
