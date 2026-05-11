### 描述

访问博客文章详情页时显示模板错误，因为 `templates/blog/post.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 访问任意博客文章，例如 `http://localhost:5000/blog/some-post-slug`

### 期望行为

看到完整的博客文章页面，包含：
- 文章标题、作者（姓名+头像）、发布日期、预估阅读时间
- 标签显示为小标签/chips
- Markdown 渲染的正文内容（标题、段落、代码块、图片、列表、表格等）
- 相关文章推荐

### 实际行为

页面报错 `TemplateNotFound: blog/post.html`。
