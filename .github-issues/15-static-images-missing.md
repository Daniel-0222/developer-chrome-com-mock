### 描述

网站的 favicon 和 Chrome logo 图片缺失。

### 复现步骤

1. 启动应用
2. 查看浏览器标签页上的 favicon
3. 查看导航栏中的 logo 区域

### 期望行为

- 浏览器标签页显示 Chrome 的彩色图标作为 favicon
- 虽然 `base.html` 中已内联了 SVG logo，但 `<link rel="icon">` 引用的外部 SVG 文件应存在

### 实际行为

浏览器请求 `/static/images/chrome-logo.svg` 时返回 404，浏览器标签页无法显示自定义 favicon。

### 补充信息

整个 `/static/images/` 目录不存在。
