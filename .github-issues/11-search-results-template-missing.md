### 描述

访问搜索结果页时显示模板错误，因为 `templates/search_results.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 在导航栏搜索框中输入关键词（如"tabs"）并回车

### 期望行为

看到搜索结果页面，显示：
- 结果总数（如"12 results for 'tabs'"）
- 每个结果包含标题链接、URL 路径、匹配文本摘要（高亮关键词）、分类标签
- 按分类过滤的选项（All、Docs、Blog、API Reference、Release Notes）
- 分页控件

### 实际行为

页面报错 `TemplateNotFound: search_results.html`。
