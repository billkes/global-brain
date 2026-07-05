# cursor-ios-batch：日志双层化（2026-07-03）

参考 WanFaGuiYi `task_logger.py`：

- **stdout 队列摘要**：`[HH:MM:SS] [i/n] App | Phase 6 工程体检 ❌ — a面 check`
- **详细日志 file-only**：断点明细、跳过原因、IAP catalog、任务描述
- **失败横幅**：`!!!!` + 前 6 条 audit 项
- **批次结束**：【一眼概览】→【结果】→ 计数；协议待补降为 🟡 非阻断

模块：`batch_run_log.py`；`batch_log.log_detail()` 写文件不刷屏。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
