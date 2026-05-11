### 描述

导航栏的"Docs"链接缺少下拉菜单。在原始网站上，点击或悬停"Docs"会展开一个下拉菜单，显示各文档子分类（Web Platform、Extensions、DevTools、Chrome OS、Web Store）。

### 复现步骤

1. 启动应用
2. 查看顶部导航栏
3. 尝试点击或悬停"Docs"链接

### 期望行为

点击或悬停"Docs"时，应出现一个下拉菜单，包含以下子分类入口：
- Web Platform
- Extensions
- DevTools
- Chrome OS
- Web Store

每个子项带有图标和简短描述。

### 实际行为

"Docs"只是一个普通链接，直接跳转到 `/docs` 页面，没有下拉菜单。
