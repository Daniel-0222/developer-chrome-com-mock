### 描述

访问 Extensions 文档首页时显示模板错误，因为 `templates/extensions/index.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 点击导航栏中的"Extensions"链接，或直接访问 `http://localhost:5000/docs/extensions`

### 期望行为

看到 Extensions 文档首页，包含：
- 左侧边栏显示 Extensions 文档的层级导航
- 主区域展示 Extensions 概述、快速入门链接和精选指南

### 实际行为

页面报错 `TemplateNotFound: extensions/index.html`。
