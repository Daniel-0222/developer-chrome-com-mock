### 描述

访问文档首页时显示模板错误，因为 `templates/docs/index.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 访问 `http://localhost:5000/docs`

### 期望行为

看到文档首页，展示各文档分类的卡片网格（Extensions、DevTools、Chrome Web Store、Web Platform、Privacy Sandbox），每个卡片包含图标、标题和简短描述。

### 实际行为

页面报错 `TemplateNotFound: docs/index.html`，无法显示文档首页。
