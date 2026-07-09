# V3 skill 准备阶段 pitfalls（20260709）

> `prepare.context` → `skill.design` → `skill.adapt` → `lock.dimensions` 共性。

## 1. batch_log 镜像 stdout 须透传 encoding

**现象**：`skill.design` 秒失败 `'_TeeStream' object has no attribute 'encoding'`。  
**根因**：`batch_log_session` 将 `sys.stdout` 换成 `_TeeStream`；ui-ux-pro-max `design_system.py` 顶层读 `sys.stdout.encoding`。  
**修复**：`_TeeStream.__getattr__` 委托 `_primary`；勿在 tee 上直接访问仅 TextIOWrapper 有的属性而不委托。

## 2. page override 路径须含 app slug

**现象**：Agent 按 `design-system/pages/*.md` 查找，实际文件在 `design-system/<slug>/pages/*.md`。  
**修复**：`skill_adapt.pages_glob_rel_from_master()`；prompt 用 `design-system/*/pages/*.md`；`设计系统建议.md` 写完整 Pages 行。

## 3. DEFAULT_PAGES 四页是设计种子非 Screen Inventory

**事实**：`welcome/home/store/export` 由 `skill.design` 硬编码生成；完整屏表在 `build.agent` 的 `功能文档.md` / `视觉蓝图.md`。

## 4. 部分步骤成功仍显示 Plan 未完成

**现象**：只跑 1-4 步，批次报告 ❌ Plan 未完成。  
**事实**：V3 完成态需 `build.agent` + `plan.gate` + `git.dev`；准备阶段单独验证不算整包完成。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-交互菜单与skill准备修复-20260709]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
