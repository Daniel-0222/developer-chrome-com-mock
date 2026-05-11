### 描述

访问 API 参考列表页时显示模板错误，因为 `templates/extensions/api_list.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 访问 `http://localhost:5000/docs/extensions/reference/api`

### 期望行为

看到 API 参考列表页，按字母或分类展示所有 `chrome.*` API（如 chrome.tabs、chrome.runtime 等），每个条目包含 API 名称、简短描述和详情链接。

### 实际行为

页面报错 `TemplateNotFound: extensions/api_list.html`。
