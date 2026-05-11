### 描述

访问任何具体文档页面时显示模板错误，因为 `templates/docs/article.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 访问任何文档页面，例如 `http://localhost:5000/docs/extensions/get-started`

### 期望行为

看到完整的文档页面，包含：
- 左侧边栏（分层导航树）
- 面包屑导航
- 文章标题和正文内容（支持 Markdown 渲染）
- 代码块带语法高亮

### 实际行为

页面报错 `TemplateNotFound: docs/article.html`。
