# 全局第二大脑 · 顶层 MOC

> PARA + MOC 架构入口。Agent 检索从此开始。  
> **MOC = Agent 导航目录；wikilink = Obsidian 图谱边。** 详见 [[核心使用规范]] §Obsidian 图谱链接。

## 一级 MOC

- [[1_项目/MOC-项目]] — 活跃项目（有 deadline / 待验收）
- [[2_领域/MOC-领域]] — 长期维护标准（无 deadline）
- [[3_资源/MOC-资源]] — 参考、模板、报告
- [[4_归档/MOC-归档]] — 已完成 / 已失效

## 元规则

- [[核心使用规范]] — PARA 落盘、MOC 命名、**文档尽量中文**
- [[Cursor全局规则]]
- [[提纯节奏]]

## 检索优先级

```
00_meta/MOC-全局大脑 → 1_项目/MOC-<项目> → 2_领域/MOC-<主题> → 3_资源/MOC-资源 → 4_归档/MOC-归档
```

## 活跃批次判定

以 `A-Crush/cursor-ios-batch/task.csv` 与 `output/` 为唯一真相源；不在其中的包视为已归档。
