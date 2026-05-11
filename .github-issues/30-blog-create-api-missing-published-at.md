### 描述

`BlogPost` 模型的 `published_at` 字段没有设置默认值，通过 `/env/blog/create` API 创建文章时会因为该字段为空而失败。

### 复现步骤

1. 启动应用
2. 发送 POST 请求到 `/env/blog/create`，body 中不包含 `published_at` 字段：
   ```json
   {"title": "Test Post", "content": "Hello", "summary": "Test"}
   ```

### 期望行为

创建博客文章时，如果未提供 `published_at`，应自动设置为当前时间。

### 实际行为

`published_at` 定义为 `nullable=False` 但没有 `default` 值，且 `/env/blog/create` 端点没有设置该字段，导致数据库插入失败抛出 `IntegrityError`。
