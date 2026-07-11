# Pawioo legal_urls 审计回馈（audit-5）

- H5 壳项目即使协议主路径是内置展示，A 面 legal_urls 仍建议保留 Dart 侧 `privacyUrl/termsUrl` 的 HTTPS 常量与 `getLegalUrls` Bridge 返回，避免审计脚本将“无 URL 常量”判为待补全状态。

## 导航
- 上级：[[4_归档/会话沉淀-已完成/索引-Pawioo]]
- 归档：[[4_归档/MOC-归档]]
