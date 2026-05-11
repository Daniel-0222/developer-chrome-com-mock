### 描述

访问 Release Notes 页面时显示模板错误，因为 `templates/release_notes/index.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 点击导航栏的"Release Notes"链接，或访问 `http://localhost:5000/release-notes`

### 期望行为

看到版本发布说明列表，按版本号倒序排列，每个条目显示 Chrome 版本号、发布日期和主要更新摘要。

### 实际行为

页面报错 `TemplateNotFound: release_notes/index.html`。
