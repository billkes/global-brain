# Cursor 全局规则配置（方案 A）

> 将下方「可直接粘贴块」完整复制到 Cursor 设置：
> `Ctrl/Cmd + ,` → `Features` → `Rules` → `Global Custom Instructions`。

---

## 可直接粘贴块

```text
# 全局第二大脑配置（方案 A）

## 基础配置
全局大脑绝对路径：/Users/ios-dev/Desktop/projects/global-brain
白名单项目路径（前缀匹配，当前为精确路径）：
- /Users/ios-dev/Desktop/projects/A-Crush
- /Users/ios-dev/Desktop/projects/online-doc
- /Users/ios-dev/Desktop/projects/WanFaGuiYi/a_side_packages

## 执行铁则
1. 获取当前工作区的根目录路径。
2. 与上方白名单逐条做前缀匹配（支持 * 通配符；精确路径视为完全匹配）。
3. 匹配成功（白名单内项目）：
   - 任何任务执行前，先读取「全局大脑绝对路径」下的 `00_meta/` 全部与各级 MOC（顶层 + 一级 + 命中主题的二级 MOC）；`pitfalls / SKILL / _sessions / 会话沉淀 / 合包索引 / 归档` 只在命中相关主题或需要具体案例时按需深读。入口 `00_meta/MOC-全局大脑.md`，检索顺序 00_meta → 1_项目/MOC-<项目> → 2_领域/MOC-<主题> → 3_资源/MOC-资源 → 4_归档/MOC-归档。
   - 优先复用已有经验，不重复造轮子。
   - 任务产出分类落盘（PARA）：跨项目通用 → 2_领域/；进行中单包 → 1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/；单包结束 → 同树会话沉淀/<项目>/（活库）；合包/对话流水 → 合包索引/ · 对话沉淀-流水/；风控 → 2_领域/App-Store-审核风控/；参考报告 → 3_资源/；真失效项目/过期规则 → 4_归档/。禁止单次会话写 2_领域 顶层。
   - 活跃批次判定：以 A-Crush/cursor-ios-batch/task.csv 与 output/ 为准。
   - 写入只落 canonical 路径（见 `1_项目/A-Crush/cursor-ios-batch/_sessions/README.md`）。
   - 以读写该路径下的 .md 文件为主；执行 SKILL 需要时，可读取对应 SKILL 目录下的配套脚本。禁止删除 4_归档/ 以外的内容。
   - 文档语言：尽量使用中文（标题、正文、表格、MOC）；代码标识符、路径、官方条文原文可保留英文。见 `00_meta/核心使用规范.md` §文档语言。
   - 图谱链接：新增非 MOC 笔记文末必须加 `## 导航` 上行链；新会话首篇须同步建/更新 `_sessions/索引-<包名>.md` 或 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-<包名>.md`。见 `00_meta/核心使用规范.md` §Obsidian 图谱链接。
4. 匹配失败（非白名单项目）：
   - 不读取、不写入全局大脑，按正常逻辑执行任务。
5. 全局大脑以结论性文本为主；已吸收的 SKILL 目录可保留其附带脚本。禁止把业务项目源码、编译产物、图片、凭证、私密 JSON/密钥等大文件或敏感文件存放到全局大脑。
```

---

## 首次使用授权说明

Cursor Agent 默认只能访问当前项目工作区。第一次访问 `/Users/ios-dev/Desktop/projects/global-brain` 时，Cursor 会弹出外部路径授权提示，点击「允许」即可，后续会自动记住。
