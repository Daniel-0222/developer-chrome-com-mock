### 描述

访问首页时显示模板错误，因为 `templates/index.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 在浏览器中访问 `http://localhost:5000/`

### 期望行为

看到完整的首页，包含：
- Hero 区域，展示"Chrome for Developers"标语和介绍文字
- 快捷链接卡片（Extensions、DevTools、Web Platform 等分类入口）
- 最近的博客文章预览（3篇）
- 页脚

### 实际行为

页面报错 `TemplateNotFound: index.html`，无法渲染任何内容。
