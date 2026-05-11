### 描述

访问博客列表页时显示模板错误，因为 `templates/blog/index.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 点击导航栏的"Blog"链接，或访问 `http://localhost:5000/blog`

### 期望行为

看到博客列表页，包含：
- 标签过滤栏（All、Extensions、DevTools、Web Platform 等）
- 按时间倒序排列的博客文章卡片（标题、作者、日期、摘要、标签）
- 分页控件

### 实际行为

页面报错 `TemplateNotFound: blog/index.html`。
