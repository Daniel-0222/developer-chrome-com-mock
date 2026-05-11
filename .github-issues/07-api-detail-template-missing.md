### 描述

访问单个 API 详情页时显示模板错误，因为 `templates/extensions/api_detail.html` 文件不存在。

### 复现步骤

1. 启动应用
2. 访问某个 API 详情页，例如 `http://localhost:5000/docs/extensions/reference/api/tabs`

### 期望行为

看到完整的 API 文档页面，包含：
- API 名称和描述
- 所需权限列表
- Types（类型定义）
- Methods（方法签名、参数表、返回类型）
- Events（事件详情）
- 代码示例
- 版本可用性标识

### 实际行为

页面报错 `TemplateNotFound: extensions/api_detail.html`。
